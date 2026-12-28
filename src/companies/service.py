"""Company onboarding helpers backed by the canonical company fiscal calendar.

Company CODAL identity is supplied by the user and is not externally verified.
The fiscal start month is never stored on the legacy Company row.
"""
from __future__ import annotations

from src.core.service_operation_logging import service_operation

from uuid import uuid4

from sqlalchemy.orm import Session

from src.companies.fiscal_calendar_service import (
    CompanyFiscalCalendarError,
    set_company_fiscal_year_start_month as set_canonical_fiscal_start_month,
)
from src.core.jalali import JalaliDate, fiscal_year_bounds, validate_jalali_date
from src.models.canonical import CanonicalCompanyFiscalCalendar, CanonicalIdentityBinding
from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
from src.models.entity import Company, Industry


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


@service_operation("companies.service.create_company")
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


@service_operation("companies.service.set_company_fiscal_year_start_month")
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


@service_operation("companies.service.require_company_fiscal_year_start_month")
def require_company_fiscal_year_start_month(session: Session, company_id: int) -> int:
    """Return the canonical configured month or fail closed when it is unknown."""
    if type(company_id) is not int or company_id <= 0:
        raise CompanyConfigurationError("COMPANY_ID_INVALID")
    calendar = session.get(CanonicalCompanyFiscalCalendar, company_id)
    if calendar is None:
        raise CompanyConfigurationError("FISCAL_YEAR_START_UNKNOWN")
    return _validate_start_month(calendar.fiscal_year_start_month)


@service_operation("companies.service.company_fiscal_year_bounds")
def company_fiscal_year_bounds(
    session: Session, company_id: int, start_year: int,
) -> tuple[JalaliDate, JalaliDate]:
    """Resolve the company's twelve-month Jalali fiscal year from canonical config."""
    month = require_company_fiscal_year_start_month(session, company_id)
    try:
        return fiscal_year_bounds(start_year, month)
    except ValueError as exc:
        raise CompanyConfigurationError("FISCAL_YEAR_BOUNDS_INVALID") from exc


@service_operation("companies.service.register_company")
def register_company(
    session: Session,
    *,
    ticker: str,
    company_name: str,
    industry_id: int,
    codal_symbol: str,
    fiscal_year_start_month: int,
    national_id: str | None = None,
    initial_shares_outstanding: int,
    initial_share_effective_jalali_date: tuple[int, int, int],
    software_use_start_jalali_date: tuple[int, int, int],
    recorded_by: str,
) -> Company:
    """Register a company and its mandatory initial share baseline atomically.

    The caller owns the transaction. A company is not report-eligible unless
    this complete operation commits successfully.

    The CODAL symbol is user-entered data, not a verified CODAL identity. An
    internal catalog row is created only to satisfy the existing canonical
    binding/admission contract; it is not an external CODAL attestation.
    The caller owns the transaction and must commit only after success.
    """
    from src.ingestion.approval_catalog import canonical_scope_json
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
    company = create_company(
        session,
        ticker=ticker,
        company_name=company_name,
        industry_id=industry_id,
        national_id=national_id,
        codal_symbol=external_identity,
    )

    company_scope = {"industry_code": industry.industry_code}
    # This is an internal registration reference, not a CODAL verification.
    # User-entered company identity is accepted without external attestation.
    approval = CanonicalApproval(
        approval_ref=f"approval:user-input-company:{uuid4().hex}",
        approval_kind="company",
        external_identity=external_identity,
        scope_json=canonical_scope_json(company_scope),
        is_active=True,
    )
    session.add(approval)
    session.flush()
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

    try:
        software_start = validate_jalali_date(
            software_use_start_jalali_date, label="software_use_start_jalali_date",
        )
        share_effective = validate_jalali_date(
            initial_share_effective_jalali_date, label="initial_share_effective_jalali_date",
        )
    except ValueError as exc:
        raise CompanyConfigurationError("COMPANY_INITIAL_JALALI_DATE_INVALID") from exc
    # Analyzer lifecycle start is an onboarding/audit boundary, not a lower
    # bound for historical legal effective dates in the share register.
    if type(initial_shares_outstanding) is not int or initial_shares_outstanding < 0:
        raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_COUNT_INVALID")
    if not isinstance(recorded_by, str) or not recorded_by.strip():
        raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_RECORDED_BY_REQUIRED")

    session.add(CompanySoftwareLifecycle(
        company_id=company.company_id,
        software_use_start_jalali_year=software_start[0],
        software_use_start_jalali_month=software_start[1],
        software_use_start_jalali_day=software_start[2],
    ))
    session.flush()
    from src.ingestion.share_history import (
        MAX_SHARES, record_share_observation, ShareObservationError,
    )
    if initial_shares_outstanding > MAX_SHARES:
        raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_COUNT_INVALID")
    try:
        record_share_observation(
            session,
            company_id=company.company_id,
            shares_outstanding=initial_shares_outstanding,
            effective_jalali_date=share_effective,
            recorded_by=recorded_by.strip(),
            change_reason="Initial company pre-registration share baseline",
        )
    except ShareObservationError as exc:
        raise CompanyConfigurationError(exc.code) from exc
    return company


@service_operation("companies.service.require_company_report_readiness")
def require_company_report_readiness(session: Session, company_id: int) -> Company:
    """Fail closed unless mandatory pre-registration is complete and consistent."""
    from sqlalchemy import select

    if type(company_id) is not int or company_id <= 0:
        raise CompanyConfigurationError("COMPANY_ID_INVALID")
    company = session.get(Company, company_id)
    if (company is None or not company.is_active or not company.ticker
            or not company.ticker.strip() or not company.company_name
            or not company.company_name.strip() or not company.codal_symbol
            or not company.codal_symbol.strip()):
        raise CompanyConfigurationError("COMPANY_PRE_REGISTRATION_INCOMPLETE")
    industry = session.get(Industry, company.industry_id)
    if industry is None:
        raise CompanyConfigurationError("COMPANY_PRE_REGISTRATION_INCOMPLETE")
    binding = session.scalar(select(CanonicalIdentityBinding).where(
        CanonicalIdentityBinding.identity_kind == "company",
        CanonicalIdentityBinding.external_identity == company.codal_symbol,
        CanonicalIdentityBinding.internal_id == company.company_id,
        CanonicalIdentityBinding.is_active.is_(True),
    ))
    if binding is None:
        raise CompanyConfigurationError("COMPANY_PRE_REGISTRATION_INCOMPLETE")
    # Preserve the fiscal-calendar diagnostic for callers and existing
    # writer contracts; readiness still fails closed when the calendar is absent.
    require_company_fiscal_year_start_month(session, company_id)

    lifecycle = session.get(CompanySoftwareLifecycle, company_id)
    if lifecycle is None:
        raise CompanyConfigurationError("COMPANY_PRE_REGISTRATION_INCOMPLETE")
    try:
        validate_jalali_date((
            lifecycle.software_use_start_jalali_year,
            lifecycle.software_use_start_jalali_month,
            lifecycle.software_use_start_jalali_day,
        ), label="software_use_start_jalali_date")
    except ValueError as exc:
        raise CompanyConfigurationError("COMPANY_PRE_REGISTRATION_INCOMPLETE") from exc

    observations = session.scalars(select(CanonicalShareObservation).where(
        CanonicalShareObservation.company_id == company_id,
        CanonicalShareObservation.supersedes_observation_id.is_(None),
    )).all()
    if not observations:
        raise CompanyConfigurationError("COMPANY_PRE_REGISTRATION_INCOMPLETE")
    valid_baseline = False
    for row in observations:
        try:
            effective = validate_jalali_date((
                row.effective_jalali_year, row.effective_jalali_month,
                row.effective_jalali_day,
            ), label="initial_share_effective_date")
        except ValueError:
            continue
        if type(row.shares_outstanding) is int and row.shares_outstanding >= 0:
            valid_baseline = True
            break
    if not valid_baseline:
        raise CompanyConfigurationError("COMPANY_PRE_REGISTRATION_INCOMPLETE")
    return company
