import json

import pytest
from sqlalchemy import create_engine, event, select
from sqlalchemy.orm import Session

from src.companies.service import (
    CompanyConfigurationError,
    company_fiscal_year_bounds,
    create_company,
    require_company_fiscal_year_start_month,
    register_company,
    set_company_fiscal_year_start_month,
)
from src.ingestion.approval_catalog import canonical_scope_json
from src.models.canonical import (
    CanonicalApproval,
    CanonicalCompanyFiscalCalendar,
    CanonicalIdentityBinding,
)
from src.models.entity import Company, Industry
from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle


@pytest.fixture
def company_session():
    engine = create_engine("sqlite:///:memory:")

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, _record):
        connection.execute("PRAGMA foreign_keys=ON")

    tables = [
        Industry.__table__,
        Company.__table__,
        CanonicalApproval.__table__,
        CanonicalIdentityBinding.__table__,
        CanonicalCompanyFiscalCalendar.__table__,
        CanonicalShareObservation.__table__,
        CompanySoftwareLifecycle.__table__,
    ]
    from src.core.database import Base
    Base.metadata.create_all(engine, tables=tables)
    session = Session(engine)
    industry = Industry(industry_code="BANK", industry_name="Bank")
    session.add(industry)
    session.flush()
    yield session, industry.industry_id
    session.close()
    engine.dispose()



def _registration_fields():
    return {
        "initial_shares_outstanding": 1000,
        "initial_share_effective_jalali_date": (1404, 1, 1),
        "software_use_start_jalali_date": (1405, 9, 29),
        "recorded_by": "test-fixture",
    }

def _create_company(session, industry_id, *, ticker="TST", name="Test Bank"):
    return create_company(
        session,
        ticker=ticker,
        company_name=name,
        industry_id=industry_id,
        codal_symbol=f"codal-{ticker.lower()}",
    )


def _bind_user_entered_company_identity(session, company, industry_code="BANK"):
    external_identity = company.codal_symbol
    approval_ref = f"approval:user-input-company:{external_identity}"
    session.add(CanonicalApproval(
        approval_ref=approval_ref,
        approval_kind="company",
        external_identity=external_identity,
        scope_json=canonical_scope_json({"industry_code": industry_code}),
        is_active=True,
    ))
    session.flush()
    session.add(CanonicalIdentityBinding(
        identity_kind="company",
        external_identity=external_identity,
        internal_id=company.company_id,
        approval_ref=approval_ref,
        is_active=True,
    ))
    session.flush()


@pytest.mark.parametrize("month", [0, 13, True, 1.0, "1", None])
def test_company_setup_rejects_invalid_fiscal_start_month(company_session, month):
    session, industry_id = company_session
    company = _create_company(session, industry_id)
    _bind_user_entered_company_identity(session, company)
    with pytest.raises(CompanyConfigurationError) as exc:
        set_company_fiscal_year_start_month(session, company.company_id, month)
    assert exc.value.code == "FISCAL_YEAR_START_MONTH_INVALID"


def test_company_creation_does_not_duplicate_fiscal_calendar_on_company_row(company_session):
    session, industry_id = company_session
    company = _create_company(session, industry_id)
    assert company.company_id is not None
    assert not hasattr(company, "fiscal_year_start_month")
    assert session.get(CanonicalCompanyFiscalCalendar, company.company_id) is None


def test_fiscal_start_requires_registered_company_binding_and_is_canonical(company_session):
    session, industry_id = company_session
    company = _create_company(session, industry_id)

    with pytest.raises(CompanyConfigurationError) as exc:
        set_company_fiscal_year_start_month(session, company.company_id, 1)
    assert exc.value.code == "COMPANY_IDENTITY_BINDING_MISSING"

    _bind_user_entered_company_identity(session, company)
    calendar = set_company_fiscal_year_start_month(session, company.company_id, 1)

    assert calendar.company_id == company.company_id
    assert calendar.fiscal_year_start_month == 1
    assert calendar.source_identity == "USER_INPUT"
    approval = session.scalar(select(CanonicalApproval).where(
        CanonicalApproval.approval_ref == calendar.approval_ref,
    ))
    assert approval.approval_kind == "fiscal_year_start_month"
    assert approval.external_identity == "codal-tst:1"
    assert json.loads(approval.scope_json) == {
        "company_id": "codal-tst", "industry_code": "BANK",
    }
    assert require_company_fiscal_year_start_month(session, company.company_id) == 1


def test_companies_have_independent_canonical_fiscal_calendars(company_session):
    session, industry_id = company_session
    first = _create_company(session, industry_id, ticker="A", name="First")
    second = _create_company(session, industry_id, ticker="B", name="Second")
    _bind_user_entered_company_identity(session, first)
    _bind_user_entered_company_identity(session, second)

    set_company_fiscal_year_start_month(session, first.company_id, 1)
    set_company_fiscal_year_start_month(session, second.company_id, 7)

    assert require_company_fiscal_year_start_month(session, first.company_id) == 1
    assert require_company_fiscal_year_start_month(session, second.company_id) == 7
    assert company_fiscal_year_bounds(session, first.company_id, 1403) == (
        (1403, 1, 1), (1403, 12, 30),
    )
    assert company_fiscal_year_bounds(session, second.company_id, 1403) == (
        (1403, 7, 1), (1404, 6, 31),
    )


def test_unknown_calendar_fails_closed(company_session):
    session, industry_id = company_session
    company = _create_company(session, industry_id)
    with pytest.raises(CompanyConfigurationError) as exc:
        require_company_fiscal_year_start_month(session, company.company_id)
    assert exc.value.code == "FISCAL_YEAR_START_UNKNOWN"



def test_register_company_creates_company_binding_and_fiscal_calendar_together(company_session):
    session, industry_id = company_session
    company = register_company(
        session,
        ticker="NEW",
        company_name="New Bank",
        industry_id=industry_id,
        codal_symbol="codal-new",
        fiscal_year_start_month=1,
        **_registration_fields(),
    )

    binding = session.scalar(select(CanonicalIdentityBinding).where(
        CanonicalIdentityBinding.internal_id == company.company_id,
        CanonicalIdentityBinding.identity_kind == "company",
        CanonicalIdentityBinding.is_active.is_(True),
    ))
    calendar = session.get(CanonicalCompanyFiscalCalendar, company.company_id)
    assert company.codal_symbol == "codal-new"
    assert binding is not None
    assert binding.external_identity == "codal-new"
    assert binding.approval_ref.startswith("approval:user-input-company:")
    assert calendar is not None
    assert calendar.fiscal_year_start_month == 1
    assert calendar.source_identity == "USER_INPUT"


def test_register_company_accepts_user_entered_codal_identity_without_external_approval(company_session):
    session, industry_id = company_session

    company = register_company(
        session,
        ticker="NEW",
        company_name="New Bank",
        industry_id=industry_id,
        codal_symbol="codal-user-entered",
        fiscal_year_start_month=1,
        **_registration_fields(),
    )

    binding = session.scalar(select(CanonicalIdentityBinding).where(
        CanonicalIdentityBinding.internal_id == company.company_id,
        CanonicalIdentityBinding.identity_kind == "company",
    ))
    assert binding is not None
    assert binding.external_identity == "codal-user-entered"
    approval = session.scalar(select(CanonicalApproval).where(
        CanonicalApproval.approval_ref == binding.approval_ref,
    ))
    assert approval is not None
    assert approval.approval_kind == "company"
    assert approval.approval_ref.startswith("approval:user-input-company:")
    assert session.get(CanonicalCompanyFiscalCalendar, company.company_id).fiscal_year_start_month == 1


def test_register_company_rejects_missing_fiscal_month_before_creating_company(company_session):
    session, industry_id = company_session
    approval = CanonicalApproval(
        approval_ref="approved-company-month",
        approval_kind="company",
        external_identity="codal-month",
        scope_json=canonical_scope_json({"industry_code": "BANK"}),
        is_active=True,
    )
    session.add(approval)
    session.flush()

    with pytest.raises(CompanyConfigurationError) as exc:
        register_company(
            session,
            ticker="NEW",
            company_name="New Bank",
            industry_id=industry_id,
            codal_symbol="codal-month",
            fiscal_year_start_month=13,
            **_registration_fields(),
        )

    assert exc.value.code == "FISCAL_YEAR_START_MONTH_INVALID"
    assert session.scalar(select(Company).where(Company.ticker == "NEW")) is None


def test_register_company_rejects_already_registered_external_identity(company_session):
    session, industry_id = company_session
    existing = _create_company(session, industry_id)
    _bind_user_entered_company_identity(session, existing)

    with pytest.raises(CompanyConfigurationError) as exc:
        register_company(
            session,
            ticker="NEW",
            company_name="Duplicate Bank",
            industry_id=industry_id,
            codal_symbol="codal-tst",
            fiscal_year_start_month=1,
            **_registration_fields(),
        )

    assert exc.value.code == "COMPANY_IDENTITY_ALREADY_BOUND"
    assert session.scalar(select(Company).where(Company.ticker == "NEW")) is None


@pytest.mark.parametrize("industry_id", [0, -1, True, 1.0, "1", None])
def test_register_company_rejects_invalid_industry_id_before_lookup(company_session, industry_id):
    session, _valid_industry_id = company_session
    with pytest.raises(CompanyConfigurationError) as exc:
        register_company(
            session,
            ticker="BAD",
            company_name="Invalid Industry",
            industry_id=industry_id,
            codal_symbol="codal-invalid-industry",
            fiscal_year_start_month=1,
            **_registration_fields(),
        )
    assert exc.value.code == "COMPANY_INDUSTRY_INVALID"
    assert session.scalar(select(Company).where(Company.ticker == "BAD")) is None


def test_register_company_ignores_inactive_external_approval_for_user_entered_identity(company_session):
    session, industry_id = company_session
    session.add(CanonicalApproval(
        approval_ref="inactive-company-approval",
        approval_kind="company",
        external_identity="codal-inactive",
        scope_json=canonical_scope_json({"industry_code": "BANK"}),
        is_active=False,
    ))
    session.flush()

    company = register_company(
        session,
        ticker="INACTIVE",
        company_name="User Entered Identity",
        industry_id=industry_id,
        codal_symbol="codal-inactive",
        fiscal_year_start_month=1,
        **_registration_fields(),
    )

    binding = session.scalar(select(CanonicalIdentityBinding).where(
        CanonicalIdentityBinding.internal_id == company.company_id,
        CanonicalIdentityBinding.identity_kind == "company",
    ))
    assert binding is not None
    assert binding.approval_ref != "inactive-company-approval"
    assert binding.approval_ref.startswith("approval:user-input-company:")


def test_register_company_validates_company_fields_before_creating_internal_reference(company_session):
    session, industry_id = company_session

    with pytest.raises(CompanyConfigurationError) as exc:
        register_company(
            session,
            ticker=" ",
            company_name="Invalid Ticker",
            industry_id=industry_id,
            codal_symbol="codal-invalid-ticker",
            fiscal_year_start_month=1,
            **_registration_fields(),
        )

    assert exc.value.code == "COMPANY_TICKER_REQUIRED"
    assert session.scalar(select(Company).where(Company.ticker == " ")) is None
    assert session.scalar(select(CanonicalApproval).where(
        CanonicalApproval.external_identity == "codal-invalid-ticker",
        CanonicalApproval.approval_kind == "company",
    )) is None
