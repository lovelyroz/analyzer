from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.api.dependencies import get_current_principal, get_db, require_permission
from src.api.schemas import CompanyRegistrationRequest, CompanyResponse, FiscalCalendarResponse, FiscalCalendarUpdateRequest, IndustryResponse
from src.authentication import AuthenticatedPrincipal
from src.companies.service import CompanyConfigurationError, register_company, set_company_fiscal_year_start_month
from src.models.canonical import CanonicalCompanyFiscalCalendar
from src.models.entity import Company, Industry

router = APIRouter(tags=["companies"])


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
                 "COMPANY_IDENTITY_BINDING_MISSING", "COMPANY_IDENTITY_BINDING_AMBIGUOUS"}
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
        session.rollback()
        _raise_company_error(exc)
    except IntegrityError as exc:
        session.rollback()
        raise HTTPException(status_code=409, detail="COMPANY_UNIQUE_CONSTRAINT_CONFLICT") from exc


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
        session.rollback()
        _raise_company_error(exc)
    except IntegrityError as exc:
        session.rollback()
        raise HTTPException(status_code=409, detail="FISCAL_CALENDAR_CONSTRAINT_CONFLICT") from exc
