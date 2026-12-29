"""Safe edits to non-identity company profile fields."""
from __future__ import annotations

from src.core.service_operation_logging import service_operation
from sqlalchemy.orm import Session

from src.companies.service import CompanyConfigurationError
from src.models.entity import Company


@service_operation("companies.profile.update_company_profile")
def update_company_profile(
    session: Session,
    *,
    company_id: int,
    ticker: str,
    company_name: str,
) -> Company:
    """Update display/profile fields while preserving legal and CODAL identity.

    Ticker and name may be corrected for the same legal entity. Industry,
    national ID, and CODAL identity are deliberately excluded because they
    participate in approval scope, legal identity, and historical report
    resolution respectively.
    """
    if type(company_id) is not int or company_id <= 0:
        raise CompanyConfigurationError("COMPANY_ID_INVALID")
    if not isinstance(ticker, str) or not ticker.strip() or len(ticker.strip()) > 50:
        raise CompanyConfigurationError("COMPANY_TICKER_INVALID")
    if (not isinstance(company_name, str) or not company_name.strip()
            or len(company_name.strip()) > 200):
        raise CompanyConfigurationError("COMPANY_NAME_INVALID")
    company = session.get(Company, company_id)
    if company is None:
        raise CompanyConfigurationError("COMPANY_NOT_FOUND")
    if not company.is_active:
        raise CompanyConfigurationError("COMPANY_INACTIVE")
    company.ticker = ticker.strip()
    company.company_name = company_name.strip()
    session.flush()
    return company
