"""Non-destructive company lifecycle operations."""
from __future__ import annotations

from sqlalchemy.orm import Session

from src.companies.service import CompanyConfigurationError
from src.models.entity import Company


def deactivate_company(session: Session, *, company_id: int) -> Company:
    """Deactivate a company without deleting or rewriting historical records."""
    if type(company_id) is not int or company_id <= 0:
        raise CompanyConfigurationError("COMPANY_ID_INVALID")
    company = session.get(Company, company_id)
    if company is None:
        raise CompanyConfigurationError("COMPANY_NOT_FOUND")
    if not company.is_active:
        raise CompanyConfigurationError("COMPANY_ALREADY_INACTIVE")
    company.is_active = False
    company.status = "INACTIVE"
    session.flush()
    return company


def activate_company(session: Session, *, company_id: int) -> Company:
    """Reactivate a previously deactivated company without changing its history."""
    if type(company_id) is not int or company_id <= 0:
        raise CompanyConfigurationError("COMPANY_ID_INVALID")
    company = session.get(Company, company_id)
    if company is None:
        raise CompanyConfigurationError("COMPANY_NOT_FOUND")
    if company.is_active:
        raise CompanyConfigurationError("COMPANY_ALREADY_ACTIVE")
    company.is_active = True
    company.status = "ACTIVE"
    session.flush()
    return company
