"""Explicit, transactional company fiscal-calendar configuration.

Callers own the SQLAlchemy transaction. This service never commits, so company
setup can persist the calendar atomically with the surrounding workflow.
"""
from __future__ import annotations

from src.core.service_operation_logging import service_operation

from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.ingestion.approval_catalog import (
    ApprovalResolutionError,
    canonical_scope_json,
    resolve_approval,
)
from src.models.canonical import (
    CanonicalApproval,
    CanonicalCompanyFiscalCalendar,
    CanonicalFinancialPeriod,
    CanonicalIdentityBinding,
)
from src.models.entity import Company, Industry


class CompanyFiscalCalendarError(ValueError):
    """Stable, payload-free failure from company calendar configuration."""

    def __init__(self, code: str) -> None:
        self.code = code
        super().__init__(code)


@service_operation("companies.fiscal_calendar_service.set_company_fiscal_year_start_month")
def set_company_fiscal_year_start_month(
    session: Session,
    *,
    company_id: int,
    fiscal_year_start_month: int,
) -> CanonicalCompanyFiscalCalendar:
    """Create or update a company's user-supplied Jalali start month.

    A changed month is rejected after any canonical period has been persisted,
    because this single-row V1 model cannot preserve effective-dated calendar
    history. The caller must invoke this function inside its transaction. An
    active canonical company binding is required; its internal registration
    reference is not evidence of external CODAL verification.
    """
    if type(company_id) is not int or company_id <= 0:
        raise CompanyFiscalCalendarError("COMPANY_ID_INVALID")
    if type(fiscal_year_start_month) is not int or not 1 <= fiscal_year_start_month <= 12:
        raise CompanyFiscalCalendarError("FISCAL_YEAR_START_MONTH_INVALID")

    company = session.get(Company, company_id)
    if company is None:
        raise CompanyFiscalCalendarError("COMPANY_NOT_FOUND")
    if not company.is_active:
        raise CompanyFiscalCalendarError("COMPANY_INACTIVE")
    industry = session.get(Industry, company.industry_id)
    if industry is None:
        raise CompanyFiscalCalendarError("COMPANY_INDUSTRY_MISSING")

    bindings = session.scalars(select(CanonicalIdentityBinding).where(
        CanonicalIdentityBinding.identity_kind == "company",
        CanonicalIdentityBinding.internal_id == company_id,
        CanonicalIdentityBinding.is_active.is_(True),
    ).order_by(CanonicalIdentityBinding.binding_id)).all()
    if not bindings:
        raise CompanyFiscalCalendarError("COMPANY_IDENTITY_BINDING_MISSING")
    if len(bindings) != 1:
        raise CompanyFiscalCalendarError("COMPANY_IDENTITY_BINDING_AMBIGUOUS")
    binding = bindings[0]

    try:
        resolve_approval(
            session,
            approval_kind="company",
            external_identity=binding.external_identity,
            expected_scope={"industry_code": industry.industry_code},
            approval_ref=binding.approval_ref,
        )
    except ApprovalResolutionError as exc:
        raise CompanyFiscalCalendarError(exc.code) from exc

    external_identity = f"{binding.external_identity}:{fiscal_year_start_month}"
    scope = {
        "company_id": binding.external_identity,
        "industry_code": industry.industry_code,
    }
    scope_json = canonical_scope_json(scope)

    calendar = session.get(CanonicalCompanyFiscalCalendar, company_id)
    if calendar is not None and calendar.fiscal_year_start_month != fiscal_year_start_month:
        has_persisted_periods = session.scalar(
            select(CanonicalFinancialPeriod.period_id)
            .where(CanonicalFinancialPeriod.company_id == company_id)
            .limit(1)
        )
        if has_persisted_periods is not None:
            raise CompanyFiscalCalendarError(
                "FISCAL_CALENDAR_CHANGE_REQUIRES_VERSIONING"
            )
    try:
        fiscal_approval = resolve_approval(
            session,
            approval_kind="fiscal_year_start_month",
            external_identity=external_identity,
            expected_scope=scope,
        )
    except ApprovalResolutionError as exc:
        if exc.code != "APPROVAL_MISSING":
            raise CompanyFiscalCalendarError(exc.code) from exc
        approval_ref = f"approval:fiscal-year-start:{uuid4().hex}"
        fiscal_approval = CanonicalApproval(
            approval_ref=approval_ref,
            approval_kind="fiscal_year_start_month",
            external_identity=external_identity,
            scope_json=scope_json,
            is_active=True,
        )
        session.add(fiscal_approval)
        session.flush()

    if calendar is not None and calendar.fiscal_year_start_month == fiscal_year_start_month:
        calendar.source_identity = "USER_INPUT"
        calendar.approval_ref = fiscal_approval.approval_ref
        session.flush()
        return calendar

    if calendar is None:
        calendar = CanonicalCompanyFiscalCalendar(
            company_id=company_id,
            fiscal_year_start_month=fiscal_year_start_month,
            source_identity="USER_INPUT",
            approval_ref=fiscal_approval.approval_ref,
        )
        session.add(calendar)
    else:
        calendar.fiscal_year_start_month = fiscal_year_start_month
        calendar.source_identity = "USER_INPUT"
        calendar.approval_ref = fiscal_approval.approval_ref
    session.flush()
    return calendar
