from __future__ import annotations

from src.api.operation_logging import log_api_failure

from dataclasses import asdict, replace
import hashlib

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.api.dependencies import get_current_principal, get_db, require_permission
from src.api.schemas import CompanyCsvCommitRequest, CompanyCsvCommitResponse, CompanyCsvPreviewResponse, CompanyCsvRequest, CompanyRegistrationRequest, CompanyResponse, FiscalCalendarResponse, FiscalCalendarUpdateRequest, IndustryResponse, SoftwareUseStartResponse, SoftwareUseStartUpdateRequest
from src.authentication import AuthenticatedPrincipal
from src.companies.service import CompanyConfigurationError, register_company, set_company_fiscal_year_start_month
from src.companies.profile_service import update_company_profile
from src.companies.lifecycle_service import activate_company, deactivate_company
from src.companies.csv_import import CompanyCsvPreview, preview_company_csv, register_company_csv_batch
from src.ingestion.share_history import ShareObservationError, set_company_software_use_start
from src.models.canonical_share import CompanySoftwareLifecycle
from src.models.canonical import CanonicalCompanyFiscalCalendar
from src.models.entity import Company, Industry

router = APIRouter(tags=["companies"])


class CompanyProfileUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ticker: str = Field(min_length=1, max_length=50)
    company_name: str = Field(min_length=1, max_length=200)


def _company_response(session: Session, company: Company) -> CompanyResponse:
    industry = session.get(Industry, company.industry_id)
    if industry is None:
        raise HTTPException(status_code=409, detail="COMPANY_INDUSTRY_MISSING")
    return CompanyResponse(
        company_id=company.company_id, ticker=company.ticker,
        company_name=company.company_name, industry_id=company.industry_id,
        industry_code=industry.industry_code, industry_name=industry.industry_name,
        codal_symbol=company.codal_symbol, national_id=company.national_id,
        is_active=bool(company.is_active),
    )


def _raise_company_error(exc: CompanyConfigurationError) -> None:
    conflicts = {"COMPANY_IDENTITY_ALREADY_BOUND", "COMPANY_NOT_FOUND",
                 "COMPANY_ALREADY_INACTIVE", "COMPANY_ALREADY_ACTIVE", "COMPANY_IDENTITY_BINDING_MISSING",
                 "COMPANY_IDENTITY_BINDING_AMBIGUOUS"}
    raise HTTPException(
        status_code=409 if exc.code in conflicts else 422, detail=exc.code
    ) from exc


@router.get("/industries", response_model=list[IndustryResponse])
def list_industries(
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(get_current_principal),
):
    rows = session.scalars(select(Industry).order_by(
        Industry.industry_name, Industry.industry_id
    )).all()
    return [IndustryResponse(
        industry_id=row.industry_id, industry_code=row.industry_code,
        industry_name=row.industry_name, parent_industry_id=row.parent_industry_id,
    ) for row in rows]


@router.get("/companies", response_model=list[CompanyResponse])
def list_companies(
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(get_current_principal),
):
    rows = session.scalars(select(Company).where(
        Company.is_active.is_(True)
    ).order_by(Company.company_name, Company.company_id)).all()
    return [_company_response(session, row) for row in rows]


@router.get("/companies/inactive", response_model=list[CompanyResponse])
def list_inactive_companies(
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
):
    rows = session.scalars(select(Company).where(
        Company.is_active.is_(False)
    ).order_by(Company.company_name, Company.company_id)).all()
    return [_company_response(session, row) for row in rows]


@router.post("/companies/{company_id}/deactivate", response_model=CompanyResponse)
def deactivate_company_endpoint(
    company_id: int,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
):
    try:
        company = deactivate_company(session, company_id=company_id)
        session.commit()
        session.refresh(company)
        return _company_response(session, company)
    except CompanyConfigurationError as exc:
        log_api_failure("companies.deactivate", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        _raise_company_error(exc)


@router.post("/companies/{company_id}/activate", response_model=CompanyResponse)
def activate_company_endpoint(
    company_id: int,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
):
    try:
        company = activate_company(session, company_id=company_id)
        session.commit()
        session.refresh(company)
        return _company_response(session, company)
    except CompanyConfigurationError as exc:
        log_api_failure("companies.activate", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        _raise_company_error(exc)


@router.post("/companies", response_model=CompanyResponse, status_code=201)
def create_company_endpoint(
    payload: CompanyRegistrationRequest,
    session: Session = Depends(get_db),
    principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
):
    try:
        company = register_company(
            session, ticker=payload.ticker, company_name=payload.company_name,
            industry_id=payload.industry_id, codal_symbol=payload.codal_symbol,
            national_id=payload.national_id,
            fiscal_year_start_month=payload.fiscal_year_start_month,
            initial_shares_outstanding=payload.initial_shares_outstanding,
            initial_share_effective_jalali_date=payload.initial_share_effective_jalali_date,
            software_use_start_jalali_date=payload.software_use_start_jalali_date,
            recorded_by=f"user:{principal.user_id}:{principal.username}",
        )
        session.commit()
        session.refresh(company)
        return _company_response(session, company)
    except CompanyConfigurationError as exc:
        log_api_failure("companies.create", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        _raise_company_error(exc)
    except IntegrityError as exc:
        log_api_failure("companies.create", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=409, detail="COMPANY_UNIQUE_CONSTRAINT_CONFLICT") from exc


@router.put("/companies/{company_id}", response_model=CompanyResponse)
def update_company_endpoint(
    company_id: int,
    payload: CompanyProfileUpdateRequest,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
):
    """Correct company name/ticker without rewriting legal or CODAL identity."""
    try:
        company = update_company_profile(
            session,
            company_id=company_id,
            ticker=payload.ticker,
            company_name=payload.company_name,
        )
        session.commit()
        session.refresh(company)
        return _company_response(session, company)
    except CompanyConfigurationError as exc:
        log_api_failure("companies.update", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        _raise_company_error(exc)
    except IntegrityError as exc:
        log_api_failure("companies.update", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(
            status_code=409, detail="COMPANY_UNIQUE_CONSTRAINT_CONFLICT"
        ) from exc


@router.get("/companies/{company_id}/fiscal-calendar", response_model=FiscalCalendarResponse)
def get_company_fiscal_calendar(
    company_id: int,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(get_current_principal),
):
    if session.get(Company, company_id) is None:
        raise HTTPException(status_code=404, detail="COMPANY_NOT_FOUND")
    calendar = session.get(CanonicalCompanyFiscalCalendar, company_id)
    return FiscalCalendarResponse(
        company_id=company_id,
        fiscal_year_start_month=calendar.fiscal_year_start_month if calendar else None,
        source_identity=calendar.source_identity if calendar else None,
    )


@router.put("/companies/{company_id}/fiscal-calendar", response_model=FiscalCalendarResponse)
def update_company_fiscal_calendar(
    company_id: int,
    payload: FiscalCalendarUpdateRequest,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
):
    try:
        calendar = set_company_fiscal_year_start_month(
            session, company_id, payload.fiscal_year_start_month
        )
        session.commit()
        session.refresh(calendar)
        return FiscalCalendarResponse(
            company_id=calendar.company_id,
            fiscal_year_start_month=calendar.fiscal_year_start_month,
            source_identity=calendar.source_identity,
        )
    except CompanyConfigurationError as exc:
        log_api_failure("companies.update_fiscal_calendar", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        _raise_company_error(exc)
    except IntegrityError as exc:
        log_api_failure("companies.update_fiscal_calendar", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=409, detail="FISCAL_CALENDAR_CONSTRAINT_CONFLICT") from exc


@router.put("/companies/{company_id}/software-use-start")
def update_company_software_use_start(
    company_id: int,
    payload: SoftwareUseStartUpdateRequest,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
) -> dict[str, object]:
    try:
        start = set_company_software_use_start(
            session,
            company_id=company_id,
            start_jalali_date=payload.start_jalali_date,
        )
        session.commit()
    except ShareObservationError as exc:
        log_api_failure("companies.update_software_use_start", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=422, detail=exc.code) from exc
    except IntegrityError as exc:
        log_api_failure("companies.update_software_use_start", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=409, detail="SOFTWARE_USE_START_CONFLICT") from exc
    return {"company_id": company_id, "start_jalali_date": list(start)}


@router.get(
    "/companies/{company_id}/software-use-start",
    response_model=SoftwareUseStartResponse,
)
def get_company_software_use_start(
    company_id: int,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(get_current_principal),
) -> SoftwareUseStartResponse:
    if session.get(Company, company_id) is None:
        raise HTTPException(status_code=404, detail="COMPANY_NOT_FOUND")
    lifecycle = session.get(CompanySoftwareLifecycle, company_id)
    start = None if lifecycle is None else (
        lifecycle.software_use_start_jalali_year,
        lifecycle.software_use_start_jalali_month,
        lifecycle.software_use_start_jalali_day,
    )
    return SoftwareUseStartResponse(company_id=company_id, start_jalali_date=start)


@router.post("/companies/csv/preview", response_model=CompanyCsvPreviewResponse)
def preview_company_csv_endpoint(
    payload: CompanyCsvRequest,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
) -> CompanyCsvPreviewResponse:
    preview = preview_company_csv(session, payload.source)
    return CompanyCsvPreviewResponse(
        can_import=preview.can_import,
        source_sha256=hashlib.sha256(payload.source.encode("utf-8")).hexdigest(),
        rows=[asdict(row) for row in preview.rows],
        issues=[asdict(issue) for issue in preview.issues],
    )


@router.post("/companies/csv/commit", response_model=CompanyCsvCommitResponse)
def commit_company_csv_endpoint(
    payload: CompanyCsvCommitRequest,
    session: Session = Depends(get_db),
    principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
) -> CompanyCsvCommitResponse:
    digest = hashlib.sha256(payload.source.encode("utf-8")).hexdigest()
    if digest != payload.source_sha256:
        raise HTTPException(status_code=409, detail="COMPANY_CSV_SOURCE_CHANGED")
    preview = preview_company_csv(session, payload.source)
    if not preview.can_import:
        raise HTTPException(status_code=422, detail="COMPANY_CSV_PREVIEW_NOT_IMPORTABLE")
    authenticated_rows = tuple(
        replace(row, recorded_by=f"user:{principal.user_id}:{principal.username}")
        for row in preview.rows
    )
    try:
        ids = register_company_csv_batch(
            session, CompanyCsvPreview(authenticated_rows, ())
        )
        session.commit()
        return CompanyCsvCommitResponse(company_ids=list(ids))
    except CompanyConfigurationError as exc:
        log_api_failure("companies.commit_csv", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        _raise_company_error(exc)
    except IntegrityError as exc:
        log_api_failure("companies.commit_csv", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=409, detail="COMPANY_CSV_CONSTRAINT_CONFLICT") from exc
