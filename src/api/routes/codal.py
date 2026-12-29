from __future__ import annotations

from src.api.operation_logging import log_api_failure

from datetime import datetime
import hashlib
from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.api.codal_service import CodalDraft, CodalDraftStore, payload_digest
from src.api.dependencies import get_current_principal, get_db, require_permission
from src.api.routes.ingestion import MAX_UPLOAD_BYTES
from src.authentication import AuthenticatedPrincipal
from src.companies.service import CompanyConfigurationError, require_company_report_readiness
from src.core.database import SessionLocal
from src.core.jalali import validate_jalali_date
from src.ingestion.approval_catalog import list_unambiguous_approvals
from src.ingestion.canonical_admission import RevisionContext
from src.ingestion.canonical_writer import (
    CanonicalWriteError,
    ReportWriteMetadata,
    ingest_excel_source,
)
from src.ingestion.common.sha256 import is_sha256
from src.ingestion.excel.adapter import CANONICAL_PLAN_READY, adapt_excel_source
from src.ingestion.excel.approval_gate import build_approval_gate
from src.ingestion.excel.catalog_mapping import CatalogMappingError, build_catalog_backed_specs
from src.ingestion.excel.canonical_input import DurationBasis, JalaliPeriod, TemporalType
from src.ingestion.excel.deterministic_matcher import match_template
from src.ingestion.excel.reader import ExcelSourceContractError, read_excel_source
from src.ingestion.excel.report_types import MONTHLY_ACTIVITY, PERIODIC_FINANCIAL
from src.ingestion.excel.template_catalog import TemplateResolutionError
from src.ingestion.excel.template_repository import TemplateCatalogRepository
from src.models.entity import Company, Industry

router = APIRouter(prefix="/ingestion/codal", tags=["CODAL XLSX"])
REPORT_TYPE_IDS = (MONTHLY_ACTIVITY, PERIODIC_FINANCIAL)


class CodalValidationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    metadata: dict[str, str] = Field(min_length=1, max_length=32)
    selections_by_coordinate: dict[str, dict[str, str]] = Field(min_length=1, max_length=2000)


def _store(request: Request) -> CodalDraftStore:
    return request.app.state.codal_drafts


def _draft_or_404(store: CodalDraftStore, draft_id: str) -> CodalDraft:
    try:
        return store.get(draft_id)
    except KeyError as exc:
        log_api_failure("codal.resolve_draft", exc, exc_traceback=exc.__traceback__)
        raise HTTPException(status_code=404, detail=str(exc)) from exc


def _companies(session: Session) -> list[dict[str, Any]]:
    rows = session.scalars(
        select(Company).where(Company.is_active.is_(True)).order_by(
            Company.company_name, Company.ticker, Company.company_id
        )
    ).all()
    result = []
    for company in rows:
        industry = session.get(Industry, company.industry_id)
        if industry is None or industry.industry_code != "BANK":
            continue
        try:
            require_company_report_readiness(session, company.company_id)
        except CompanyConfigurationError as exc:
            log_api_failure("codal.company_configuration_skipped", exc, level=30, exc_traceback=exc.__traceback__)
            continue
        result.append({
            "company_id": company.company_id,
            "ticker": company.ticker,
            "company_name": company.company_name,
            "codal_symbol": company.codal_symbol,
        })
    return result


@router.get("/options")
def codal_options(
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(get_current_principal),
) -> dict[str, object]:
    scenarios = list_unambiguous_approvals(
        session, approval_kind="scenario", expected_scope={}
    )
    standards: dict[str, list[dict[str, str]]] = {}
    for report_type in REPORT_TYPE_IDS:
        choices = list_unambiguous_approvals(
            session,
            approval_kind="extraction_standard",
            expected_scope={"industry_code": "BANK", "report_type_id": report_type},
        )
        standards[report_type] = [
            {"identity": item.external_identity, "approval_ref": item.approval_ref}
            for item in choices.choices
        ]
    return {
        "companies": _companies(session),
        "report_type_ids": list(REPORT_TYPE_IDS),
        "scenarios": [
            {"identity": item.external_identity, "approval_ref": item.approval_ref}
            for item in scenarios.choices
            if item.external_identity in {"ACTUAL", "FORECAST", "PLAN"}
        ],
        "extraction_standards": standards,
    }


async def _read_limited_body(request: Request) -> bytes:
    chunks: list[bytes] = []
    length = 0
    async for chunk in request.stream():
        length += len(chunk)
        if length > MAX_UPLOAD_BYTES:
            raise HTTPException(status_code=413, detail="CODAL_XLSX_TOO_LARGE")
        chunks.append(chunk)
    if not length:
        raise HTTPException(status_code=422, detail="CODAL_XLSX_EMPTY")
    return b"".join(chunks)


@router.post("/drafts")
async def create_codal_draft(
    request: Request,
    filename: str = Query(min_length=1, max_length=255),
    company_id: int = Query(gt=0),
    report_type_id: str = Query(min_length=1, max_length=100),
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(get_current_principal),
) -> dict[str, object]:
    if Path(filename).suffix.lower() != ".xlsx":
        raise HTTPException(status_code=415, detail="CODAL_XLSX_REQUIRED")
    if report_type_id not in REPORT_TYPE_IDS:
        raise HTTPException(status_code=422, detail="REPORT_TYPE_INVALID")
    company = session.get(Company, company_id)
    industry = session.get(Industry, company.industry_id) if company else None
    if company is None or not company.is_active or industry is None or industry.industry_code != "BANK":
        raise HTTPException(status_code=404, detail="CODAL_COMPANY_NOT_FOUND")
    try:
        require_company_report_readiness(session, company_id)
        template_record, template = TemplateCatalogRepository(session).resolve(
            company_external_id=company.codal_symbol,
            report_type_id=report_type_id,
        )
    except (CompanyConfigurationError, TemplateResolutionError) as exc:
        log_api_failure("codal.create_draft", exc, exc_traceback=exc.__traceback__)
        raise HTTPException(status_code=422, detail=getattr(exc, "code", str(exc))) from exc

    content = await _read_limited_body(request)
    store = _store(request)
    draft = store.create(
        content=content,
        filename=Path(filename).name,
        company_id=company.company_id,
        company_external_id=company.codal_symbol,
        company_name=company.company_name,
        report_type_id=report_type_id,
        template_id=template.template_id,
        template_version=template_record.version_label,
        template_sha256=template_record.definition_sha256,
        owned_cells=(),
    )
    try:
        try:
            observation = read_excel_source(draft.path)
        except ExcelSourceContractError as exc:
            log_api_failure("codal.create_draft", exc, exc_traceback=exc.__traceback__)
            raise HTTPException(
                status_code=422,
                detail={
                    "code": "EXCEL_SOURCE_CONTRACT_INVALID",
                    "diagnostics": sorted({item.code for item in exc.observation.diagnostics}),
                    "source_sha256": draft.source_sha256,
                },
            ) from exc
        match = match_template(template, observation)
        if match.status != "MATCHED":
            raise HTTPException(
                status_code=422,
                detail={
                    "code": "EXCEL_TEMPLATE_NOT_MATCHED",
                    "diagnostics": [item.code for item in match.diagnostics],
                    "source_sha256": draft.source_sha256,
                },
            )
        # Template ownership ranges and literal source values are returned only
        # as a review aid; the API repeats matching and Admission before commit.
        from openpyxl.utils.cell import coordinate_to_tuple, range_boundaries

        cells = []
        for cell in observation.cells:
            if cell.cell_ref.worksheet_ordinal != match.worksheet_ordinal:
                continue
            row, column = coordinate_to_tuple(cell.cell_ref.coordinate)
            owners = []
            for owner, bounds in match.owned_coordinate_map:
                left, top, right, bottom = range_boundaries(bounds)
                if left <= column <= right and top <= row <= bottom:
                    owners.append(owner)
            if len(owners) != 1:
                continue
            if cell.value_kind.value == "PRESENT_TEXT":
                literal = cell.text_value or ""
            elif cell.value_kind.value == "PRESENT_NUMBER":
                literal = cell.numeric_lexical or str(cell.numeric_value)
            elif cell.value_kind.value == "BLANK":
                literal = "[خالی]"
            else:
                literal = "[مقدار غیرمجاز]"
            cells.append((cell.cell_ref.coordinate, owners[0], cell.value_kind.value, literal))
        draft.owned_cells = tuple(cells)
        return {
            "draft_id": draft.draft_id,
            "filename": draft.filename,
            "source_sha256": draft.source_sha256,
            "source_byte_length": draft.byte_length,
            "worksheet_count": len(observation.worksheets),
            "template_id": draft.template_id,
            "template_version": draft.template_version,
            "match_status": match.status,
            "owned_cells": [list(item) for item in draft.owned_cells],
        }
    except Exception as exc:
        log_api_failure("codal.create_draft", exc, exc_traceback=exc.__traceback__)
        # Failed inspection cannot leave a reusable uninspected upload behind.
        store.mark_committed(draft)
        raise


@router.get("/drafts/{draft_id}/mapping-options")
def mapping_options(
    draft_id: str,
    request: Request,
    metric_id: str | None = None,
    temporal_type: str = "DURATION",
    duration_basis: str = "YTD",
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(get_current_principal),
) -> dict[str, list[str]]:
    draft = _draft_or_404(_store(request), draft_id)
    metrics = list_unambiguous_approvals(
        session, approval_kind="metric", expected_scope={"industry_code": "BANK"}
    )
    result = {"metrics": [item.external_identity for item in metrics.choices]}
    if not metric_id:
        return result
    for field, kind in (
        ("source_units", "source_unit"),
        ("source_currencies", "source_currency"),
        ("source_scales", "source_scale"),
    ):
        choices = list_unambiguous_approvals(
            session, approval_kind=kind, expected_scope={"metric_id": metric_id}
        )
        result[field] = [item.external_identity for item in choices.choices]
    period = list_unambiguous_approvals(
        session,
        approval_kind="period_mapping",
        expected_scope={
            "report_type_id": draft.report_type_id,
            "temporal_type": temporal_type,
            "duration_basis": duration_basis if temporal_type == "DURATION" else "INSTANT",
        },
    )
    result["period_mappings"] = [item.external_identity for item in period.choices]
    template_scope = {
        "report_type_id": draft.report_type_id,
        "template_id": draft.template_id,
        "template_version": draft.template_version,
        "template_sha256": draft.template_sha256.lower(),
    }
    result["source_labels"] = [""] + [
        item.external_identity for item in list_unambiguous_approvals(
            session, approval_kind="source_label", expected_scope=template_scope
        ).choices
    ]
    result["source_headers"] = [""] + [
        item.external_identity for item in list_unambiguous_approvals(
            session, approval_kind="source_header", expected_scope=template_scope
        ).choices
    ]
    return result


def _build_draft(
    draft: CodalDraft, values: dict[str, str]
) -> tuple[RevisionContext, ReportWriteMetadata, JalaliPeriod]:
    def required(key: str) -> str:
        value = values.get(key, "")
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key.upper()}_MISSING")
        return value.strip()

    def jalali(key: str) -> tuple[int, int, int]:
        try:
            parts = tuple(int(part) for part in required(key).replace("-", "/").split("/"))
            return validate_jalali_date(parts, label=key)
        except ValueError as exc:
            raise ValueError("JALALI_DATE_INVALID") from exc

    report_id = required("report_id")
    report_version_id = required("report_version_id")
    source_identity = required("source_identity")
    revision_identity = required("revision_identity")
    standard_id = required("extraction_standard_id")
    standard_ref = required("extraction_standard_approval_ref")
    title = required("title")
    scenario = required("scenario")
    if scenario not in {"ACTUAL", "FORECAST", "PLAN"}:
        raise ValueError("SCENARIO_INVALID")
    scenario_ref = required("scenario_approval_ref")
    try:
        version_number = int(required("version_number"))
        publication_datetime = datetime.fromisoformat(required("publication_datetime"))
    except ValueError as exc:
        raise ValueError("REPORT_VERSION_METADATA_INVALID") from exc
    if version_number < 1:
        raise ValueError("VERSION_NUMBER_INVALID")
    if publication_datetime.tzinfo is None or publication_datetime.utcoffset() is None:
        raise ValueError("PUBLICATION_TIMEZONE_REQUIRED")
    flags = {}
    for key in ("is_audited", "is_restated"):
        raw = values.get(key)
        if raw not in {"بله", "خیر"}:
            raise ValueError(f"{key.upper()}_INVALID")
        flags[key] = raw == "بله"
    try:
        temporal = TemporalType(required("temporal_type"))
    except ValueError as exc:
        raise ValueError("TEMPORAL_TYPE_INVALID") from exc
    start, end = jalali("period_start"), jalali("period_end")
    if temporal is TemporalType.INSTANT:
        if start != end or values.get("duration_basis", ""):
            raise ValueError("INSTANT_PERIOD_INVALID")
        basis = None
    else:
        if start >= end:
            raise ValueError("DURATION_PERIOD_INVALID")
        try:
            basis = DurationBasis(required("duration_basis"))
        except ValueError as exc:
            raise ValueError("DURATION_BASIS_REQUIRED") from exc
        if draft.report_type_id == PERIODIC_FINANCIAL and basis is not DurationBasis.YTD:
            raise ValueError("BANK_PERIODIC_DURATION_MUST_BE_YTD")
    revision = RevisionContext(
        report_id=report_id,
        report_version_id=report_version_id,
        company_id=draft.company_external_id,
        source_identity=source_identity,
        revision_identity=revision_identity,
        source_artifact_sha256=draft.source_sha256,
        extraction_standard_id=standard_id,
        extraction_standard_approval_ref=standard_ref,
    )
    metadata = ReportWriteMetadata(
        title=title,
        version_number=version_number,
        publication_datetime=publication_datetime,
        is_audited=flags["is_audited"],
        is_restated=flags["is_restated"],
        scenario_approval_ref=scenario_ref,
        scenario=scenario,
    )
    return revision, metadata, JalaliPeriod(temporal, start, end, basis)


def _admit(
    session: Session, draft: CodalDraft, body: CodalValidationRequest
) -> tuple[RevisionContext, ReportWriteMetadata, JalaliPeriod, dict[str, object], object]:
    revision, metadata, period = _build_draft(draft, body.metadata)
    company = session.get(Company, draft.company_id)
    if company is None or company.codal_symbol != draft.company_external_id:
        raise ValueError("CODAL_DRAFT_COMPANY_CHANGED")
    require_company_report_readiness(session, company.company_id)
    record, template = TemplateCatalogRepository(session).resolve(
        company_external_id=draft.company_external_id,
        report_type_id=draft.report_type_id,
    )
    if (
        template.template_id != draft.template_id
        or record.version_label != draft.template_version
        or record.definition_sha256.lower() != draft.template_sha256.lower()
    ):
        raise ValueError("CODAL_TEMPLATE_CHANGED_AFTER_INSPECTION")
    specs = build_catalog_backed_specs(
        session,
        company_id=draft.company_external_id,
        report_type_id=draft.report_type_id,
        report_version_id=revision.report_version_id,
        industry_code="BANK",
        template_id=draft.template_id,
        template_version=draft.template_version,
        template_sha256=draft.template_sha256,
        period=period,
        selections_by_coordinate=body.selections_by_coordinate,
    )
    gate = build_approval_gate(SessionLocal, metadata)
    adapted = adapt_excel_source(
        draft.path,
        template_repository=TemplateCatalogRepository(session),
        template_session=session,
        company_id=draft.company_external_id,
        report_type_id=draft.report_type_id,
        selections_by_coordinate=specs,
        expected_source_sha256=draft.source_sha256,
        admit=True,
        revision=revision,
        approval_validator=gate,
    )
    return revision, metadata, period, specs, adapted


@router.post("/drafts/{draft_id}/validate")
def validate_codal_draft(
    draft_id: str,
    body: CodalValidationRequest,
    request: Request,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(get_current_principal),
) -> dict[str, object]:
    draft = _draft_or_404(_store(request), draft_id)
    try:
        _revision, _metadata, _period, _specs, adapted = _admit(session, draft, body)
    except (ValueError, CatalogMappingError, TemplateResolutionError) as exc:
        log_api_failure("codal.validate_draft", exc, exc_traceback=exc.__traceback__)
        return {
            "ready": False,
            "code": getattr(exc, "code", str(exc)),
            "coordinate": getattr(exc, "coordinate", None),
        }
    diagnostics = [item.code for item in adapted.diagnostics]
    if adapted.status != CANONICAL_PLAN_READY or adapted.admission_plan is None:
        return {"ready": False, "status": adapted.status, "diagnostics": diagnostics}
    digest = payload_digest(body.model_dump(mode="json"))
    _store(request).mark_validated(draft, digest)
    plan = adapted.admission_plan
    return {
        "ready": True,
        "status": adapted.status,
        "source_sha256": draft.source_sha256,
        "facts": len(plan.facts),
        "duplicates": plan.duplicate_count,
        "diagnostics": diagnostics,
    }


@router.post("/drafts/{draft_id}/commit")
def commit_codal_draft(
    draft_id: str,
    body: CodalValidationRequest,
    request: Request,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
) -> dict[str, object]:
    store = _store(request)
    draft = _draft_or_404(store, draft_id)
    digest = payload_digest(body.model_dump(mode="json"))
    if draft.validated_payload_sha256 != digest:
        raise HTTPException(status_code=409, detail="CODAL_VALIDATION_REQUIRED_OR_STALE")
    try:
        if hashlib.sha256(draft.path.read_bytes()).hexdigest() != draft.source_sha256:
            raise HTTPException(status_code=409, detail="CODAL_DRAFT_FILE_CHANGED")
        revision, metadata, _period, specs, adapted = _admit(session, draft, body)
        if adapted.status != CANONICAL_PLAN_READY or adapted.admission_plan is None:
            raise HTTPException(status_code=422, detail="CODAL_ADMISSION_FAILED")
        session.rollback()
        _adapted, result = ingest_excel_source(
            draft.path,
            company_id=draft.company_external_id,
            report_type_id=draft.report_type_id,
            selections_by_coordinate=specs,
            revision=revision,
            metadata=metadata,
            session_factory=SessionLocal,
            expected_source_sha256=draft.source_sha256,
        )
    except CanonicalWriteError as exc:
        log_api_failure("codal.commit_draft", exc, exc_traceback=exc.__traceback__)
        raise HTTPException(status_code=422, detail=exc.code) from exc
    except (ValueError, CatalogMappingError, TemplateResolutionError) as exc:
        log_api_failure("codal.commit_draft", exc, exc_traceback=exc.__traceback__)
        raise HTTPException(status_code=422, detail=getattr(exc, "code", str(exc))) from exc
    store.mark_committed(draft)
    return {
        "ingestion_id": result.ingestion_id,
        "report_version_id": result.report_version_id,
        "inserted_count": result.inserted_count,
        "duplicate_count": result.duplicate_count,
        "source_sha256": draft.source_sha256,
    }
