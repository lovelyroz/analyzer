"""Company setup and explicit fiscal-calendar setting updates."""
from __future__ import annotations

from sqlalchemy.orm import Session

from src.core.jalali import JalaliDate, fiscal_year_bounds
from src.models.entity import Company


JALALI_MONTH_NAMES = (
    "فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور",
    "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند",
)


class CompanyConfigurationError(ValueError):
    """Invalid or incomplete company configuration supplied by a caller."""


def _validate_start_month(value: object, *, required: bool) -> int | None:
    if value is None and not required:
        return None
    if type(value) is not int or not 1 <= value <= 12:
        raise CompanyConfigurationError("fiscal_year_start_month must be an integer from 1 to 12")
    return value


def create_company(
    session: Session,
    *,
    ticker: str,
    company_name: str,
    industry_id: int,
    fiscal_year_start_month: int,
    national_id: str | None = None,
    codal_symbol: str | None = None,
) -> Company:
    """Add a company with the required explicit fiscal-year start month.

    The caller owns transaction commit/rollback.
    """
    month = _validate_start_month(fiscal_year_start_month, required=True)
    company = Company(
        ticker=ticker,
        company_name=company_name,
        industry_id=industry_id,
        national_id=national_id,
        codal_symbol=codal_symbol,
        fiscal_year_start_month=month,
    )
    session.add(company)
    session.flush()
    return company


def set_company_fiscal_year_start_month(
    session: Session, company_id: int, fiscal_year_start_month: int,
) -> Company:
    """Explicitly set or change a company's fiscal start month."""
    month = _validate_start_month(fiscal_year_start_month, required=True)
    company = session.get(Company, company_id)
    if company is None:
        raise CompanyConfigurationError("company not found")
    company.fiscal_year_start_month = month
    session.flush()
    return company


def require_company_fiscal_year_start_month(company: Company) -> int:
    """Return the configured month or stop dependent period calculations."""
    month = _validate_start_month(company.fiscal_year_start_month, required=False)
    if month is None:
        raise CompanyConfigurationError("company fiscal-year start month is unknown")
    return month


def company_fiscal_year_bounds(
    session: Session, company_id: int, start_year: int,
) -> tuple[JalaliDate, JalaliDate]:
    """Resolve a company's configured twelve-month Jalali fiscal-year interval."""
    company = session.get(Company, company_id)
    if company is None:
        raise CompanyConfigurationError("company not found")
    return fiscal_year_bounds(
        start_year,
        require_company_fiscal_year_start_month(company),
    )
