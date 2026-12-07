import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker

from src.companies.service import (
    CompanyConfigurationError,
    company_fiscal_year_bounds,
    create_company,
    require_company_fiscal_year_start_month,
    set_company_fiscal_year_start_month,
)
from src.core.jalali import fiscal_year_bounds
from src.migrations.runner import _apply_company_fiscal_start_month
from src.models.entity import Company, Industry


@pytest.fixture
def company_session():
    engine = create_engine("sqlite:///:memory:")
    Industry.__table__.create(engine)
    Company.__table__.create(engine)
    session = sessionmaker(bind=engine)()
    industry = Industry(industry_code="TEST", industry_name="Test")
    session.add(industry)
    session.flush()
    yield session, industry.industry_id
    session.close()
    engine.dispose()


@pytest.mark.parametrize("month", [0, 13, True, 1.0, "1"])
def test_company_setup_rejects_invalid_fiscal_start_month(company_session, month):
    session, industry_id = company_session
    with pytest.raises(CompanyConfigurationError):
        create_company(
            session, ticker="BAD", company_name="Bad", industry_id=industry_id,
            fiscal_year_start_month=month,
        )


def test_company_table_constraint_rejects_invalid_fiscal_start_month(company_session):
    session, industry_id = company_session
    session.add(Company(
        ticker="BAD", company_name="Bad", industry_id=industry_id,
        fiscal_year_start_month=13,
    ))
    with pytest.raises(IntegrityError):
        session.flush()
    session.rollback()


def test_company_fiscal_migration_keeps_unknown_legacy_setting_null():
    engine = create_engine("sqlite:///:memory:")
    with engine.begin() as connection:
        connection.execute(text(
            "CREATE TABLE companies (company_id INTEGER PRIMARY KEY, ticker TEXT NOT NULL)"
        ))
        connection.execute(text(
            "INSERT INTO companies (company_id, ticker) VALUES (1, 'OLD')"
        ))
    _apply_company_fiscal_start_month(engine)
    with engine.connect() as connection:
        assert connection.execute(text(
            "SELECT fiscal_year_start_month FROM companies WHERE company_id = 1"
        )).scalar_one() is None
    engine.dispose()


def test_company_setting_is_required_persisted_and_independent(company_session):
    session, industry_id = company_session
    first = create_company(
        session, ticker="A", company_name="First", industry_id=industry_id,
        fiscal_year_start_month=1,
    )
    second = create_company(
        session, ticker="B", company_name="Second", industry_id=industry_id,
        fiscal_year_start_month=7,
    )
    assert session.get(Company, first.company_id).fiscal_year_start_month == 1
    assert session.get(Company, second.company_id).fiscal_year_start_month == 7
    assert company_fiscal_year_bounds(session, first.company_id, 1403) == (
        (1403, 1, 1), (1403, 12, 30),
    )
    assert company_fiscal_year_bounds(session, second.company_id, 1403) == (
        (1403, 7, 1), (1404, 6, 31),
    )


def test_unknown_legacy_setting_fails_closed_and_explicit_edit_sets_it(company_session):
    session, industry_id = company_session
    legacy = Company(ticker="OLD", company_name="Old", industry_id=industry_id)
    session.add(legacy)
    session.flush()
    with pytest.raises(CompanyConfigurationError, match="unknown"):
        require_company_fiscal_year_start_month(legacy)
    set_company_fiscal_year_start_month(session, legacy.company_id, 4)
    assert require_company_fiscal_year_start_month(legacy) == 4


@pytest.mark.parametrize("year,month,end", [
    (1403, 1, (1403, 12, 30)),  # leap year, Esfand 30
    (1402, 1, (1402, 12, 29)),
    (1404, 7, (1405, 6, 31)),
    (1404, 12, (1405, 11, 30)),
])
def test_jalali_fiscal_year_bounds_cover_twelve_months(year, month, end):
    assert fiscal_year_bounds(year, month) == ((year, month, 1), end)


@pytest.mark.parametrize("month", [0, 13, True])
def test_jalali_fiscal_year_bounds_reject_invalid_month(month):
    with pytest.raises(ValueError):
        fiscal_year_bounds(1403, month)
