from datetime import date
from decimal import Decimal

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.core.database import Base
from src.ingestion.common.atomic import IngestionAuditError
from src.ingestion.service import FxRateInput, ingest_fx_rates, ingest_ohlc_csv
from src.models.audit import IngestionRun
from src.models.entity import Company, Industry
from src.models.fx import FXRate
from src.models.market import MarketDaily
from src.authentication import create_initial_admin, create_user_as_admin, authenticate, revoke_session


@pytest.fixture
def db(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'atomic-test.db'}")
    Base.metadata.create_all(engine)
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    with factory() as session:
        industry = Industry(industry_code="BANK", industry_name="Banking")
        session.add(industry)
        session.flush()
        session.add(Company(ticker="SAMAN", company_name="Saman", industry_id=industry.industry_id,
                            codal_symbol="SAMAN", status="ACTIVE", is_active=True))
        session.commit()
    yield engine, factory
    engine.dispose()


def market_csv(tmp_path, rows):
    path = tmp_path / "market.csv"
    path.write_text("J-Date,Ticker,Close,Volume,No,Value,Open,High,Low,Final\n" +
                    "".join(",".join(map(str, row)) + ",90,110,80,999\n" for row in rows),
                    encoding="utf-8")
    return path


def market_row(day, close="100", volume="10", count="2", value="1000"):
    return [f"1404-01-{day:02d}", "SAMAN", close, volume, count, value]


def fx(rate, day=1, *, rate_type="FREE_MARKET"):
    return FxRateInput(rate=Decimal(str(rate)), rate_type=rate_type,
                       jalali_year=1404, jalali_month=1, jalali_day=day,
                       source="TEST")


def test_market_valid_multirow_batch_and_independent_value(db, tmp_path):
    _, factory = db
    with factory() as session:
        result = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1), market_row(2, value="1234")]))
        assert (result.status, result.records_inserted, result.records_duplicated) == ("COMPLETED", 2, 0)
        rows = session.query(MarketDaily).order_by(MarketDaily.jalali_day).all()
        assert [r.value for r in rows] == [Decimal("1000.00"), Decimal("1234.00")]
        assert all(
            (r.open_price, r.high_price, r.low_price) ==
            (Decimal("90.00"), Decimal("110.00"), Decimal("80.00"))
            and r.adjusted_close is None for r in rows
        )


def test_market_invalid_row_rejects_whole_batch(db, tmp_path):
    _, factory = db
    with factory() as session:
        result = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1), market_row(2, volume="bad")]))
        assert result.status == "FAILED" and result.records_inserted == 0
        assert result.records_failed == 2 and result.records_invalid == 1
        assert session.query(MarketDaily).count() == 0
        run = session.get(IngestionRun, result.ingestion_id)
        assert run.status == "FAILED" and run.records_inserted == 0 and run.records_failed == 2
        assert "invalid_count=1" in run.error_log


def test_market_ticker_codal_symbol_conflict_rejects_batch(db, tmp_path):
    _, factory = db
    with factory() as session:
        original = session.query(Company).filter_by(ticker="SAMAN").one()
        # The CSV ticker resolves to this company, but its approved CODAL
        # symbol differs; the ingestion must reject rather than guess identity.
        original.codal_symbol = "SAMAN-ALT"
        session.commit()
        result = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1)]))
        assert result.status == "FAILED"
        audit = session.get(IngestionRun, result.ingestion_id)
        assert "ROW_1_TICKER_IDENTITY_CONFLICT" in audit.error_log


def test_market_duplicate_keys_and_existing_replays_are_rejected(db, tmp_path):
    _, factory = db
    path = market_csv(tmp_path, [market_row(1), market_row(1)])
    with factory() as session:
        duplicate_batch = ingest_ohlc_csv(session, path)
        assert duplicate_batch.status == "FAILED"
        assert duplicate_batch.records_inserted == 0
        assert duplicate_batch.records_duplicated == 0
        assert session.query(MarketDaily).count() == 0
    with factory() as session:
        first = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1)]))
        assert first.status == "COMPLETED" and first.records_inserted == 1
    with factory() as session:
        replay = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1)]))
        assert replay.status == "FAILED" and replay.records_inserted == 0
        assert replay.records_duplicated == 0
        assert replay.records_invalid == 1
        assert session.query(MarketDaily).count() == 1


def test_market_inbatch_conflict_rejects_batch(db, tmp_path):
    _, factory = db
    with factory() as session:
        result = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1), market_row(1, close="101")]))
        assert result.status == "FAILED" and result.records_inserted == 0
        assert session.query(MarketDaily).count() == 0


def test_market_existing_payload_conflict_rejects_batch(db, tmp_path):
    _, factory = db
    with factory() as session:
        assert ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1)])).status == "COMPLETED"
    with factory() as session:
        result = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1, close="999"), market_row(2)]))
        assert result.status == "FAILED" and result.records_inserted == 0
        assert session.query(MarketDaily).count() == 1
        assert session.query(MarketDaily).filter_by(jalali_day=1).one().close_price == Decimal("100.00")


def test_market_commit_failure_rolls_back_pending_writes_and_audits_failed(db, tmp_path, monkeypatch):
    _, factory = db
    with factory() as session:
        real_commit = session.commit
        calls = 0
        def fail_second_commit():
            nonlocal calls
            calls += 1
            if calls == 2:
                raise RuntimeError("sensitive injected failure payload")
            return real_commit()
        monkeypatch.setattr(session, "commit", fail_second_commit)
        result = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1), market_row(2)]))
        monkeypatch.setattr(session, "commit", real_commit)
        assert result.status == "FAILED" and result.records_inserted == 0
        assert session.query(MarketDaily).count() == 0
        run = session.get(IngestionRun, result.ingestion_id)
        assert run.status == "FAILED" and run.records_failed == 2
        assert "sensitive" not in (run.error_log or "")


def test_fx_valid_batch_duplicate_replay_and_no_second_conversion(db):
    _, factory = db
    with factory() as session:
        result = ingest_fx_rates(session, [fx("123456.78"), fx("123456.78")])
        assert result.status == "COMPLETED" and result.records_inserted == 1
        assert result.records_duplicated == 1
        assert session.query(FXRate).one().rate == Decimal("123456.7800")
        run = session.get(IngestionRun, result.ingestion_id)
        assert run.records_found == 2 and run.records_inserted == 1 and run.records_updated == 0
        assert "duplicate_count=1" in run.error_log and "invalid_count=0" in run.error_log
    with factory() as session:
        replay = ingest_fx_rates(session, [fx("123456.78")])
        assert replay.status == "COMPLETED" and replay.records_duplicated == 1
        assert replay.records_inserted == 0


def test_fx_invalid_batch_rejects_all_rows(db):
    _, factory = db
    with factory() as session:
        result = ingest_fx_rates(session, [fx("123"), fx("0", day=2)])
        assert result.status == "FAILED" and result.records_inserted == 0
        assert result.records_failed == 2 and result.records_invalid == 1
        assert session.query(FXRate).count() == 0


def test_fx_inbatch_and_existing_conflicts_fail_without_overwrite(db):
    _, factory = db
    with factory() as session:
        result = ingest_fx_rates(session, [fx("100"), fx("101")])
        assert result.status == "FAILED" and session.query(FXRate).count() == 0
        assert ingest_fx_rates(session, [fx("100")]).records_inserted == 1
    with factory() as session:
        result = ingest_fx_rates(session, [fx("101"), fx("200", day=2)])
        assert result.status == "FAILED" and result.records_inserted == 0
        assert session.query(FXRate).count() == 1
        assert session.query(FXRate).one().rate == Decimal("100.0000")


def test_exchange_center_is_accepted_after_schema_migration(db):
    _, factory = db
    with factory() as session:
        result = ingest_fx_rates(session, [fx("100", rate_type="EXCHANGE_CENTER")])
        assert result.status == "COMPLETED" and result.records_inserted == 1
        assert session.query(FXRate).filter_by(rate_type="EXCHANGE_CENTER").count() == 1
        run = session.get(IngestionRun, result.ingestion_id)
        assert run.status == "COMPLETED"


def test_fx_commit_failure_rolls_back_and_records_failed(db, monkeypatch):
    _, factory = db
    with factory() as session:
        real_commit = session.commit
        calls = 0
        def fail_second_commit():
            nonlocal calls
            calls += 1
            if calls == 2:
                raise RuntimeError("injected")
            return real_commit()
        monkeypatch.setattr(session, "commit", fail_second_commit)
        result = ingest_fx_rates(session, [fx("123"), fx("456", day=2)])
        monkeypatch.setattr(session, "commit", real_commit)
        assert result.status == "FAILED" and session.query(FXRate).count() == 0
        assert session.get(IngestionRun, result.ingestion_id).status == "FAILED"


def test_started_audit_failure_does_not_write_canonical_data(db, monkeypatch):
    _, factory = db
    with factory() as session:
        real_commit = session.commit
        monkeypatch.setattr(session, "commit", lambda: (_ for _ in ()).throw(RuntimeError("audit unavailable")))
        with pytest.raises(RuntimeError, match="unable to persist STARTED or FAILED"):
            ingest_fx_rates(session, [fx("123")])
        monkeypatch.setattr(session, "commit", real_commit)
        assert session.query(FXRate).count() == 0
        assert session.query(IngestionRun).count() == 0


def test_two_independent_sessions_observe_replay_and_conflict(db, tmp_path):
    _, factory = db
    with factory() as first_session:
        first = ingest_fx_rates(first_session, [fx("123")])
        assert first.records_inserted == 1
    with factory() as second_session:
        replay = ingest_fx_rates(second_session, [fx("123")])
        assert replay.records_duplicated == 1 and replay.records_inserted == 0
    with factory() as third_session:
        conflict = ingest_fx_rates(third_session, [fx("124")])
        assert conflict.status == "FAILED" and third_session.query(FXRate).count() == 1
    market_path = market_csv(tmp_path, [market_row(3)])
    with factory() as market_session_one:
        assert ingest_ohlc_csv(market_session_one, market_path).records_inserted == 1
    with factory() as market_session_two:
        replay = ingest_ohlc_csv(market_session_two, market_path)
        assert replay.status == "FAILED"
        assert replay.records_duplicated == 0 and replay.records_inserted == 0
        assert replay.records_invalid == 1




def test_admin_principal_is_snapshotted_on_fx_ingestion_run(db):
    _, factory = db
    with factory() as session:
        create_initial_admin(session, username="rootadmin", display_name="Root Admin",
                             password="strong-admin-password-123")
        session.commit()
        principal = authenticate(session, username="rootadmin",
                                 password="strong-admin-password-123")
        result = ingest_fx_rates(session, [fx("123")], principal=principal)
        run = session.get(IngestionRun, result.ingestion_id)
        assert result.status == "COMPLETED"
        assert run.actor_user_id == principal.user_id
        assert run.actor_role == "ADMIN"


def test_market_fx_refuses_pending_work_before_principal_validation(db):
    _, factory = db
    with factory() as session:
        create_initial_admin(session, username="rootadmin", display_name="Root Admin",
                             password="strong-admin-password-123")
        session.commit()
        principal = authenticate(session, username="rootadmin",
                                 password="strong-admin-password-123")
        unrelated = Industry(industry_code="OTHER", industry_name="Unrelated")
        session.add(unrelated)

        with pytest.raises(IngestionAuditError, match="pending caller changes"):
            ingest_fx_rates(session, [fx("123")], principal=principal)

        assert unrelated in session.new
        assert not any(isinstance(item, IngestionRun) for item in session.new)


def test_non_admin_principal_is_rejected_before_market_fx_audit(db, tmp_path):
    _, factory = db
    with factory() as session:
        create_initial_admin(session, username="rootadmin", display_name="Root Admin",
                             password="strong-admin-password-123")
        session.commit()
        admin = authenticate(session, username="rootadmin",
                             password="strong-admin-password-123")
        create_user_as_admin(session, actor=admin, username="viewer01",
                             display_name="Viewer", password="strong-viewer-password-123",
                             role="VIEWER")
        session.commit()
        viewer = authenticate(session, username="viewer01",
                              password="strong-viewer-password-123")
        with pytest.raises(PermissionError, match="MARKET_FX_INGEST_ADMIN_REQUIRED"):
            ingest_fx_rates(session, [fx("123")], principal=viewer)
        assert session.query(IngestionRun).count() == 0


def test_revoked_admin_session_is_rejected_for_market_fx_ingestion(db):
    _, factory = db
    with factory() as session:
        create_initial_admin(session, username="rootadmin", display_name="Root Admin",
                             password="strong-admin-password-123")
        session.commit()
        principal = authenticate(session, username="rootadmin",
                                 password="strong-admin-password-123")
        revoke_session(session, principal)
        with pytest.raises(PermissionError, match="APPLICATION_SESSION_INVALID_OR_EXPIRED"):
            ingest_fx_rates(session, [fx("123")], principal=principal)
        assert session.query(IngestionRun).count() == 0



def test_admin_attribution_survives_failed_fx_batch(db):
    _, factory = db
    with factory() as session:
        create_initial_admin(session, username="rootadmin", display_name="Root Admin",
                             password="strong-admin-password-123")
        session.commit()
        principal = authenticate(session, username="rootadmin",
                                 password="strong-admin-password-123")
        result = ingest_fx_rates(session, [fx("0")], principal=principal)
        run = session.get(IngestionRun, result.ingestion_id)
        assert result.status == "FAILED"
        assert run.actor_user_id == principal.user_id
        assert run.actor_role == "ADMIN"


def test_admin_principal_is_snapshotted_on_market_ingestion(db, tmp_path):
    _, factory = db
    with factory() as session:
        create_initial_admin(session, username="rootadmin", display_name="Root Admin",
                             password="strong-admin-password-123")
        session.commit()
        principal = authenticate(session, username="rootadmin",
                                 password="strong-admin-password-123")
        result = ingest_ohlc_csv(
            session, market_csv(tmp_path, [market_row(5)]), principal=principal
        )
        run = session.get(IngestionRun, result.ingestion_id)
        assert result.status == "COMPLETED"
        assert run.actor_user_id == principal.user_id
        assert run.actor_role == "ADMIN"



def test_market_batch_resolves_multiple_companies_by_ticker(db, tmp_path):
    _, factory = db
    with factory() as session:
        industry = session.query(Industry).filter_by(industry_code="BANK").one()
        session.add(Company(
            ticker="MELI", company_name="Melli", industry_id=industry.industry_id,
            codal_symbol="MELI", status="ACTIVE", is_active=True,
        ))
        session.commit()
        first = market_row(1)
        second = market_row(1, close="200", volume="20", count="4", value="4000")
        second[1] = "MELI"
        result = ingest_ohlc_csv(
            session, market_csv(tmp_path, [first, second])
        )
        assert result.status == "COMPLETED"
        assert result.records_inserted == 2
        rows = session.query(MarketDaily).order_by(MarketDaily.company_id).all()
        assert {row.source_ticker for row in rows} == {"SAMAN", "MELI"}
        assert len({row.company_id for row in rows}) == 2
