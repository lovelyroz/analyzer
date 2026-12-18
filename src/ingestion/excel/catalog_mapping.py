"""Build explicit per-coordinate canonical input specs from exact-scope approvals.

This is a non-persisting boundary. It never guesses identities or approval
references: every supplied identity is resolved against one exact active scope.
The canonical writer repeats all approval and binding checks before persistence.
"""
from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from sqlalchemy.orm import Session

from src.ingestion.approval_catalog import ApprovalResolutionError, resolve_approval
from src.ingestion.common.sha256 import normalize_sha256
from src.ingestion.excel.canonical_input import (
    ApprovedSelection,
    CanonicalInputSpec,
    JalaliPeriod,
    TemporalType,
)
from src.ingestion.excel.report_types import CONTROLLED_REPORT_TYPES


class CatalogMappingError(ValueError):
    """Stable, payload-free mapping construction failure."""

    def __init__(self, code: str, coordinate: str | None = None) -> None:
        self.code = code
        self.coordinate = coordinate
        super().__init__(code)


def _identity(value: object, key: str) -> str:
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise CatalogMappingError(f"{key.upper()}_IDENTITY_INVALID")
    return value


def _approved(
    session: Session,
    *,
    kind: str,
    identity: str,
    scope: Mapping[str, str],
    coordinate: str,
) -> ApprovedSelection:
    try:
        row = resolve_approval(
            session,
            approval_kind=kind,
            external_identity=identity,
            expected_scope=scope,
        )
    except ApprovalResolutionError as exc:
        raise CatalogMappingError(exc.code, coordinate) from exc
    return ApprovedSelection(identity, True, 1, row.approval_ref)


def build_catalog_backed_specs(
    session: Session,
    *,
    company_id: str,
    report_type_id: str,
    report_version_id: str,
    industry_code: str,
    template_id: str,
    template_version: str,
    template_sha256: str,
    period: JalaliPeriod,
    selections_by_coordinate: Mapping[str, Mapping[str, str]],
) -> dict[str, CanonicalInputSpec]:
    """Resolve all coordinate semantics through writer-compatible approval scopes."""
    company_id = _identity(company_id, "company")
    report_type_id = _identity(report_type_id, "report_type")
    report_version_id = _identity(report_version_id, "report_version")
    industry_code = _identity(industry_code, "industry")
    template_id = _identity(template_id, "template")
    template_version = _identity(template_version, "template_version")
    if report_type_id not in CONTROLLED_REPORT_TYPES:
        raise CatalogMappingError("REPORT_TYPE_UNSUPPORTED")
    if industry_code != "BANK":
        raise CatalogMappingError("INDUSTRY_OUT_OF_SCOPE")
    if not isinstance(template_sha256, str) or len(template_sha256) != 64:
        raise CatalogMappingError("TEMPLATE_HASH_INVALID")
    if not isinstance(period, JalaliPeriod) or period.temporal_type is None:
        raise CatalogMappingError("PERIOD_MISSING")
    if not isinstance(selections_by_coordinate, Mapping) or not selections_by_coordinate:
        raise CatalogMappingError("COORDINATE_SELECTIONS_MISSING")

    company = _approved(
        session, kind="company", identity=company_id,
        scope={"industry_code": industry_code}, coordinate="",
    )
    report_type = _approved(
        session, kind="report_type", identity=report_type_id,
        scope={"company_id": company_id}, coordinate="",
    )
    report_version = _approved(
        session, kind="report_version", identity=report_version_id,
        scope={
            "company_id": company_id,
            "report_type_id": report_type_id,
            "report_version_id": report_version_id,
        }, coordinate="",
    )
    duration_basis = (
        period.duration_basis.value
        if period.temporal_type is TemporalType.DURATION and period.duration_basis is not None
        else "INSTANT"
    )
    period_scope = {
        "report_type_id": report_type_id,
        "temporal_type": period.temporal_type.value,
        "duration_basis": duration_basis,
    }
    template_scope = {
        "report_type_id": report_type_id,
        "template_id": template_id,
        "template_version": template_version,
        "template_sha256": normalize_sha256(template_sha256),
    }

    output: dict[str, CanonicalInputSpec] = {}
    for raw_coordinate, raw in selections_by_coordinate.items():
        coordinate = _identity(raw_coordinate, "source_coordinate")
        if coordinate in output:
            raise CatalogMappingError("SOURCE_COORDINATE_DUPLICATE", coordinate)
        if not isinstance(raw, Mapping):
            raise CatalogMappingError("COORDINATE_SELECTION_INVALID", coordinate)
        metric_id = _identity(raw.get("metric"), "metric")
        metric = _approved(
            session, kind="metric", identity=metric_id,
            scope={"industry_code": industry_code}, coordinate=coordinate,
        )
        unit_id = _identity(raw.get("source_unit"), "source_unit")
        currency_id = _identity(raw.get("source_currency"), "source_currency")
        scale_id = _identity(raw.get("source_scale"), "source_scale")
        unit = _approved(
            session, kind="source_unit", identity=unit_id,
            scope={"metric_id": metric_id}, coordinate=coordinate,
        )
        currency = _approved(
            session, kind="source_currency", identity=currency_id,
            scope={"metric_id": metric_id}, coordinate=coordinate,
        )
        scale = _approved(
            session, kind="source_scale", identity=scale_id,
            scope={"metric_id": metric_id}, coordinate=coordinate,
        )
        period_mapping_id = _identity(raw.get("period_mapping"), "period_mapping")
        period_mapping = _approved(
            session, kind="period_mapping", identity=period_mapping_id,
            scope=period_scope, coordinate=coordinate,
        )

        label = None
        label_id = raw.get("source_label")
        if label_id:
            label_id = _identity(label_id, "source_label")
            label = _approved(
                session, kind="source_label", identity=label_id,
                scope=template_scope, coordinate=coordinate,
            )
        header = None
        header_id = raw.get("source_header")
        if header_id:
            header_id = _identity(header_id, "source_header")
            header = _approved(
                session, kind="source_header", identity=header_id,
                scope=template_scope, coordinate=coordinate,
            )
        output[coordinate] = CanonicalInputSpec(
            company=company,
            report_type=report_type,
            report_version=report_version,
            metric=metric,
            source_unit=unit,
            source_currency=currency,
            source_scale=scale,
            period=period,
            period_mapping=period_mapping,
            source_label=label,
            source_header=header,
        )
    return output
