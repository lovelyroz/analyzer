"""Company onboarding helpers backed by the canonical company fiscal calendar.

Company identity must be approved before a fiscal calendar can be configured.
The fiscal start month is never stored on the legacy Company row.
"""
from __future__ import annotations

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

    The company fiscal calendar is configured separately, after the canonical
    company identity has been approved and bound. This prevents a legacy
    Company column from becoming a second source of fiscal-calendar truth.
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
    """Persist explicit user input in the canonical calendar after identity approval."""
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
