"""Company onboarding helpers backed by the canonical company fiscal calendar.

Company CODAL identity is supplied by the user and is not externally verified.
The fiscal start month is never stored on the legacy Company row.
"""
from __future__ import annotations

from uuid import uuid4

from sqlalchemy.orm import Session

from src.companies.fiscal_calendar_service import (
    CompanyFiscalCalendarError,
    set_company_fiscal_year_start_month as set_canonical_fiscal_start_month,
)
from src.core.jalali import JalaliDate, fiscal_year_bounds
from src.models.canonical import CanonicalCompanyFiscalCalendar
from src.models.entity import Company


JALALI_MONTH_NAMES = (
    "فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور",
    "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند",
)


class CompanyConfigurationError(ValueError):
    """Invalid or incomplete company configuration supplied by a caller."""

    def __init__(self, code: str) -> None:
        self.code = code
        super().__init__(code)


def _validate_start_month(value: object) -> int:
    if type(value) is not int or not 1 <= value <= 12:
        raise CompanyConfigurationError("FISCAL_YEAR_START_MONTH_INVALID")
    return value


def create_company(
    session: Session,
    *,
    ticker: str,
    company_name: str,
    industry_id: int,
    national_id: str | None = None,
    codal_symbol: str | None = None,
) -> Company:
    """Create the base company row; caller owns transaction commit/rollback.

    The company fiscal calendar is configured separately. This prevents a
    legacy Company column from becoming a second source of fiscal-calendar truth.
    """
    if not isinstance(ticker, str) or not ticker.strip():
        raise CompanyConfigurationError("COMPANY_TICKER_REQUIRED")
    if not isinstance(company_name, str) or not company_name.strip():
        raise CompanyConfigurationError("COMPANY_NAME_REQUIRED")
    if type(industry_id) is not int or industry_id <= 0:
        raise CompanyConfigurationError("COMPANY_INDUSTRY_INVALID")
    company = Company(
        ticker=ticker.strip(),
        company_name=company_name.strip(),
        industry_id=industry_id,
        national_id=national_id,
        codal_symbol=codal_symbol,
    )
    session.add(company)
    session.flush()
    return company


def set_company_fiscal_year_start_month(
    session: Session, company_id: int, fiscal_year_start_month: int,
) -> CanonicalCompanyFiscalCalendar:
    """Persist the user's explicit fiscal-start month in the canonical calendar."""
    month = _validate_start_month(fiscal_year_start_month)
    try:
        return set_canonical_fiscal_start_month(
            session,
            company_id=company_id,
            fiscal_year_start_month=month,
        )
    except CompanyFiscalCalendarError as exc:
        raise CompanyConfigurationError(exc.code) from exc


def require_company_fiscal_year_start_month(session: Session, company_id: int) -> int:
    """Return the canonical configured month or fail closed when it is unknown."""
    if type(company_id) is not int or company_id <= 0:
        raise CompanyConfigurationError("COMPANY_ID_INVALID")
    calendar = session.get(CanonicalCompanyFiscalCalendar, company_id)
    if calendar is None:
        raise CompanyConfigurationError("FISCAL_YEAR_START_UNKNOWN")
    return _validate_start_month(calendar.fiscal_year_start_month)


def company_fiscal_year_bounds(
    session: Session, company_id: int, start_year: int,
) -> tuple[JalaliDate, JalaliDate]:
    """Resolve the company's twelve-month Jalali fiscal year from canonical config."""
    month = require_company_fiscal_year_start_month(session, company_id)
    try:
        return fiscal_year_bounds(start_year, month)
    except ValueError as exc:
        raise CompanyConfigurationError("FISCAL_YEAR_BOUNDS_INVALID") from exc


def register_company(
    session: Session,
    *,
    ticker: str,
    company_name: str,
    industry_id: int,
    codal_symbol: str,
    fiscal_year_start_month: int,
    national_id: str | None = None,
) -> Company:
    """Register a company using user-supplied CODAL identity and fiscal month.

    The CODAL symbol is user-entered data, not a verified CODAL identity. An
    internal catalog row is created only to satisfy the existing canonical
    binding/admission contract; it is not an external CODAL attestation.
    The caller owns the transaction and must commit only after success.
    """
    from src.ingestion.approval_catalog import (
        ApprovalResolutionError,
        canonical_scope_json,
        resolve_approval,
    )
    from sqlalchemy import select

    from src.models.canonical import CanonicalApproval, CanonicalIdentityBinding
    from src.models.entity import Industry

    if not isinstance(codal_symbol, str) or not codal_symbol.strip():
        raise CompanyConfigurationError("COMPANY_CODAL_IDENTITY_REQUIRED")
    month = _validate_start_month(fiscal_year_start_month)
    if type(industry_id) is not int or industry_id <= 0:
        raise CompanyConfigurationError("COMPANY_INDUSTRY_INVALID")
    industry = session.get(Industry, industry_id)
    if industry is None:
        raise CompanyConfigurationError("COMPANY_INDUSTRY_INVALID")
    external_identity = codal_symbol.strip()
    existing_binding = session.scalar(select(CanonicalIdentityBinding).where(
        CanonicalIdentityBinding.identity_kind == "company",
        CanonicalIdentityBinding.external_identity == external_identity,
    ))
    if existing_binding is not None:
        raise CompanyConfigurationError("COMPANY_IDENTITY_ALREADY_BOUND")
    company_scope = {"industry_code": industry.industry_code}
    try:
        approval = resolve_approval(
            session,
            approval_kind="company",
            external_identity=external_identity,
            expected_scope=company_scope,
        )
    except ApprovalResolutionError as exc:
        if exc.code != "APPROVAL_MISSING":
            raise CompanyConfigurationError(exc.code) from exc
        # Internal user-input registration token required by the current FK and
        # canonical ingestion contract. It does not assert CODAL verification.
        approval = CanonicalApproval(
            approval_ref=f"approval:user-input-company:{uuid4().hex}",
            approval_kind="company",
            external_identity=external_identity,
            scope_json=canonical_scope_json(company_scope),
            is_active=True,
        )
        session.add(approval)
        session.flush()

    company = create_company(
        session,
        ticker=ticker,
        company_name=company_name,
        industry_id=industry_id,
        national_id=national_id,
        codal_symbol=external_identity,
    )
    binding = CanonicalIdentityBinding(
        identity_kind="company",
        external_identity=external_identity,
        internal_id=company.company_id,
        approval_ref=approval.approval_ref,
        is_active=True,
    )
    session.add(binding)
    session.flush()
    set_company_fiscal_year_start_month(
        session, company.company_id, month,
    )
    return company
