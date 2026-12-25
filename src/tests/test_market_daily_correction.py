from decimal import Decimal

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from src.ingestion.market.correction import correct_market_daily
from src.migrations.runner import MigrationRunner
from src.models.entity import Company, Industry
from src.models.market import MarketDaily, MarketDailyCorrection


class _AllowMarketCorrection:
    def authorize_market_correction(self, _session, *, market_data_id):
        assert market_data_id > 0
        return "authenticated-market-approver-01"


class _DenyMarketCorrection:
    def authorize_market_correction(self, _session, *, market_data_id):
        raise PermissionError("MARKET_CORRECTION_PERMISSION_DENIED")


class _MissingActorMarketCorrection:
    def authorize_market_correction(self, _session, *, market_data_id):
        return " "


@pytest.fixture
def db():
    engine = create_engine("sqlite:///:memory:")
    assert MigrationRunner(engine).upgrade() == 29
    factory = sessionmaker(bind=engine)
    with factory() as session:
        industry = Industry(industry_code="TEST", industry_name="Test")
        session.add(industry)
        session.flush()
        company = Company(
            ticker="SAMAN", codal_symbol="SAMAN",
            company_name="Saman", industry_id=industry.industry_id,
        )
        session.add(company)
        session.flush()
        row = MarketDaily(
            company_id=company.company_id, trade_date=None,
            jalali_year=1403, jalali_month=2, jalali_day=10,
            open_price=Decimal("101"), high_price=Decimal("110"),
            low_price=Decimal("99"), close_price=Decimal("105"),
            volume=1000, value=Decimal("100000"), trade_count=12,
            source_jalali_date="1403-02-10", source_ticker="SAMAN",
            source_name="Saman", source="SAMAN_MARKET_CSV",
        )
        session.add(row)
        session.commit()
        yield session, row
    engine.dispose()


def test_correction_requires_formal_audit_and_preserves_identity(db):
    session, row = db
    row_id = row.market_data_id
    row.close_price = Decimal("106")
    with pytest.raises(Exception, match="MARKET_CORRECTION_REQUIRED"):
        session.flush()
    session.rollback()

    correction = correct_market_daily(
        session, market_data_id=row_id,
        corrected_values={"close_price": Decimal("106")},
        reason="Corrected close from verified exchange record",
        authorizer=_AllowMarketCorrection(),
    )
    refreshed = session.get(MarketDaily, row_id)
    assert refreshed.close_price == Decimal("106")
    assert correction.market_data_id == row_id
    assert correction.reason.startswith("Corrected close")
    assert correction.authorized_actor == "authenticated-market-approver-01"
    assert correction.recorded_at is not None
    assert session.query(MarketDailyCorrection).count() == 1
    assert correction.prior_payload_json != correction.corrected_payload_json

    with pytest.raises(Exception, match="MARKET_ECONOMIC_KEY_IMMUTABLE"):
        session.execute(
            text("UPDATE market_daily SET jalali_day=11 WHERE market_data_id=:id"),
            {"id": row_id},
        )
    session.rollback()


def test_correction_rejects_missing_reason_actor_and_noop(db):
    session, row = db
    with pytest.raises(ValueError, match="MARKET_CORRECTION_REASON_REQUIRED"):
        correct_market_daily(
            session, market_data_id=row.market_data_id,
            corrected_values={"close_price": Decimal("106")},
            reason=" ", authorizer=_AllowMarketCorrection(),
        )
    with pytest.raises(PermissionError, match="MARKET_CORRECTION_AUTHENTICATED_ACTOR_REQUIRED"):
        correct_market_daily(
            session, market_data_id=row.market_data_id,
            corrected_values={"close_price": Decimal("106")},
            reason="valid reason", authorizer=_MissingActorMarketCorrection(),
        )
    with pytest.raises(ValueError, match="MARKET_CORRECTION_NO_PAYLOAD_CHANGE"):
        correct_market_daily(
            session, market_data_id=row.market_data_id,
            corrected_values={"close_price": row.close_price},
            reason="No actual change", authorizer=_AllowMarketCorrection(),
        )
    assert session.query(MarketDailyCorrection).count() == 0


def test_correction_audit_is_append_only(db):
    session, row = db
    correction = correct_market_daily(
        session, market_data_id=row.market_data_id,
        corrected_values={"close_price": Decimal("106")},
        reason="Verified correction", authorizer=_AllowMarketCorrection(),
    )
    with pytest.raises(Exception, match="MARKET_CORRECTION_AUDIT_APPEND_ONLY"):
        session.execute(
            text("UPDATE market_daily_corrections SET reason='rewritten' WHERE correction_id=:id"),
            {"id": correction.correction_id},
        )
    session.rollback()
    with pytest.raises(Exception, match="MARKET_CORRECTION_AUDIT_APPEND_ONLY"):
        session.execute(
            text("DELETE FROM market_daily_corrections WHERE correction_id=:id"),
            {"id": correction.correction_id},
        )
    session.rollback()



def test_correction_denied_by_host_authorizer_is_not_recorded(db):
    session, row = db
    with pytest.raises(PermissionError, match="MARKET_CORRECTION_PERMISSION_DENIED"):
        correct_market_daily(
            session, market_data_id=row.market_data_id,
            corrected_values={"close_price": Decimal("106")},
            reason="Attempt without permission",
            authorizer=_DenyMarketCorrection(),
        )
    assert session.query(MarketDailyCorrection).count() == 0
    assert session.get(MarketDaily, row.market_data_id).close_price == Decimal("105")


def test_correction_does_not_accept_caller_supplied_actor_string(db):
    session, row = db
    with pytest.raises(TypeError):
        correct_market_daily(
            session, market_data_id=row.market_data_id,
            corrected_values={"close_price": Decimal("106")},
            reason="Caller cannot assert identity",
            authorizer=_AllowMarketCorrection(),
            authorized_actor="forged-actor",
        )
    assert session.query(MarketDailyCorrection).count() == 0
