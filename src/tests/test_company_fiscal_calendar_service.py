import json

import pytest
from sqlalchemy import create_engine, event, select
from sqlalchemy.orm import Session

from src.core.database import Base
from src.companies.fiscal_calendar_service import (
    CompanyFiscalCalendarError,
    set_company_fiscal_year_start_month,
)
from src.models.canonical import (
    CanonicalApproval,
    CanonicalCompanyFiscalCalendar,
    CanonicalFinancialPeriod,
    CanonicalIdentityBinding,
)
from src.models.entity import Company, Industry


@pytest.fixture
def session(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'fiscal-calendar.sqlite'}")

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, _record):
        connection.execute("PRAGMA foreign_keys=ON")

    tables = [
        Industry.__table__,
        Company.__table__,
        CanonicalApproval.__table__,
        CanonicalIdentityBinding.__table__,
        CanonicalCompanyFiscalCalendar.__table__,
        CanonicalFinancialPeriod.__table__,
    ]
    Base.metadata.create_all(engine, tables=tables)
    with Session(engine) as db:
        with db.begin():
            industry = Industry(industry_code="BANK", industry_name="Bank")
            db.add(industry)
            db.flush()
            company = Company(
                ticker="TST", company_name="Test Bank",
                industry_id=industry.industry_id, codal_symbol="company-test",
            )
            db.add(company)
            db.flush()
            company_approval = CanonicalApproval(
                approval_ref="approval-company-test",
                approval_kind="company",
                external_identity="company-test",
                scope_json=json.dumps({"industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
                is_active=True,
            )
            db.add(company_approval)
            db.flush()
            db.add(CanonicalIdentityBinding(
                identity_kind="company", external_identity="company-test",
                internal_id=company.company_id,
                approval_ref=company_approval.approval_ref, is_active=True,
            ))
            db.flush()
            company_id = company.company_id
        yield db, company_id
    engine.dispose()


def test_company_fiscal_calendar_is_created_from_explicit_user_input(session):
    db, company_id = session
    with db.begin():
        calendar = set_company_fiscal_year_start_month(
            db, company_id=company_id, fiscal_year_start_month=1,
        )
        assert calendar.company_id == company_id
        assert calendar.fiscal_year_start_month == 1
        assert calendar.source_identity == "USER_INPUT"
        approval = db.scalar(select(CanonicalApproval).where(
            CanonicalApproval.approval_ref == calendar.approval_ref,
        ))
        assert approval.approval_kind == "fiscal_year_start_month"
        assert approval.external_identity == "company-test:1"
        assert json.loads(approval.scope_json) == {
            "company_id": "company-test", "industry_code": "BANK",
        }


def test_company_fiscal_calendar_can_be_explicitly_changed_and_reselected(session):
    db, company_id = session
    with db.begin():
        first = set_company_fiscal_year_start_month(
            db, company_id=company_id, fiscal_year_start_month=1,
        )
        first_ref = first.approval_ref
    with db.begin():
        changed = set_company_fiscal_year_start_month(
            db, company_id=company_id, fiscal_year_start_month=4,
        )
        assert changed.fiscal_year_start_month == 4
        assert changed.approval_ref != first_ref
    with db.begin():
        restored = set_company_fiscal_year_start_month(
            db, company_id=company_id, fiscal_year_start_month=1,
        )
        assert restored.fiscal_year_start_month == 1
        assert restored.approval_ref == first_ref


@pytest.mark.parametrize("month", [0, 13, True, 1.0, "1", None])
def test_company_fiscal_calendar_rejects_invalid_month(session, month):
    db, company_id = session
    with pytest.raises(CompanyFiscalCalendarError) as exc:
        with db.begin():
            set_company_fiscal_year_start_month(
                db, company_id=company_id, fiscal_year_start_month=month,
            )
    assert exc.value.code == "FISCAL_YEAR_START_MONTH_INVALID"


def test_company_fiscal_calendar_requires_approved_company_identity(session):
    db, company_id = session
    with db.begin():
        db.query(CanonicalIdentityBinding).delete()
    with pytest.raises(CompanyFiscalCalendarError) as exc:
        with db.begin():
            set_company_fiscal_year_start_month(
                db, company_id=company_id, fiscal_year_start_month=1,
            )
    assert exc.value.code == "COMPANY_IDENTITY_BINDING_MISSING"



def test_company_fiscal_calendar_change_is_blocked_after_periods_exist(session):
    db, company_id = session
    with db.begin():
        set_company_fiscal_year_start_month(
            db, company_id=company_id, fiscal_year_start_month=1,
        )
        db.add(CanonicalFinancialPeriod(
            company_id=company_id,
            temporal_type="DURATION",
            start_year=1404, start_month=1, start_day=1,
            end_year=1404, end_month=3, end_day=31,
            months_length=3,
        ))
    with pytest.raises(CompanyFiscalCalendarError) as exc:
        with db.begin():
            set_company_fiscal_year_start_month(
                db, company_id=company_id, fiscal_year_start_month=4,
            )
    assert exc.value.code == "FISCAL_CALENDAR_CHANGE_REQUIRES_VERSIONING"
    calendar = db.get(CanonicalCompanyFiscalCalendar, company_id)
    assert calendar.fiscal_year_start_month == 1
