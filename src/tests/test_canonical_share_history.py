from datetime import date, datetime, timezone

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy import inspect, text
from sqlalchemy.exc import DBAPIError
from sqlalchemy.orm import Session

from src.ingestion.share_history import ShareObservationError, record_share_observation
from src.ingestion import share_history as share_history_service
from src.forecast.canonical_adapter import load_canonical_weighted_shares
from src.forecast.canonical_queries import load_canonical_share_history
from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
from src.models.entity import Company, Industry
from src.models.period import FinancialPeriod
from src.migrations.runner import MigrationRunner


@pytest.fixture
def share_session():
    engine = create_engine("sqlite:///:memory:")
    MigrationRunner(engine).upgrade()
    with Session(engine) as session:
        industry = Industry(industry_code="BANK", industry_name="Bank")
        session.add(industry)
        session.flush()
        company = Company(ticker="TST", company_name="Test", industry_id=industry.industry_id,
                          is_active=True)
        session.add(company)
        session.flush()
        session.add(CompanySoftwareLifecycle(
            company_id=company.company_id,
            software_use_start_jalali_year=1404,
            software_use_start_jalali_month=1,
            software_use_start_jalali_day=1,
        ))
        session.flush()
        yield session, company.company_id
    engine.dispose()


def test_manual_observation_accepts_zero_and_uses_server_utc_timestamp(share_session):
    session, company_id = share_session
    receipt = record_share_observation(
        session, company_id=company_id, shares_outstanding=0,
        effective_jalali_date=(1404, 1, 1),
    )
    assert receipt.shares_outstanding == 0
    assert receipt.effective_jalali_date == (1404, 1, 1)
    assert receipt.recorded_at_utc.endswith("+00:00")
    stored = session.get(CanonicalShareObservation, receipt.share_observation_id).recorded_at
    assert stored is not None
    assert stored.microsecond == datetime.fromisoformat(receipt.recorded_at_utc).microsecond


def test_service_recording_precision_preserves_pit_correction_visibility(
        share_session, monkeypatch):
    class FixedDateTime(datetime):
        ticks = 0

        @classmethod
        def now(cls, tz=None):
            cls.ticks += 1
            value = datetime(2025, 4, 1, 12, 0, 0, 100 + cls.ticks)
            return value.replace(tzinfo=tz) if tz is not None else value

    monkeypatch.setattr(share_history_service, "datetime", FixedDateTime)
    session, company_id = share_session
    original = record_share_observation(
        session, company_id=company_id, shares_outstanding=100,
        effective_jalali_date=(1404, 1, 1),
    )
    correction = record_share_observation(
        session, company_id=company_id, shares_outstanding=120,
        effective_jalali_date=(1404, 1, 1),
        supersedes_observation_id=original.share_observation_id,
    )
    original_time = datetime.fromisoformat(original.recorded_at_utc)
    correction_time = datetime.fromisoformat(correction.recorded_at_utc)
    assert original_time.microsecond != correction_time.microsecond
    assert original_time.replace(microsecond=0) == correction_time.replace(microsecond=0)

    cutoff_between = original_time + (correction_time - original_time) / 2
    before_correction = load_canonical_share_history(
        session, company_id, cutoff=cutoff_between,
    )
    after_correction = load_canonical_share_history(
        session, company_id, cutoff=correction_time,
    )
    assert [row.share_observation_id for row in before_correction.observations] == [
        original.share_observation_id,
    ]
    assert [row.share_observation_id for row in after_correction.observations] == [
        correction.share_observation_id,
    ]


def test_correction_appends_and_requires_the_latest_same_company_date(share_session):
    session, company_id = share_session
    original = record_share_observation(
        session, company_id=company_id, shares_outstanding=100,
        effective_jalali_date=(1404, 1, 1),
    )
    correction = record_share_observation(
        session, company_id=company_id, shares_outstanding=120,
        effective_jalali_date=(1404, 1, 1),
        supersedes_observation_id=original.share_observation_id,
    )
    rows = session.scalars(select(CanonicalShareObservation).order_by(
        CanonicalShareObservation.share_observation_id)).all()
    assert len(rows) == 2
    assert correction.supersedes_observation_id == original.share_observation_id
    with pytest.raises(ShareObservationError, match="SHARE_OBSERVATION_ALREADY_SUPERSEDED"):
        record_share_observation(
            session, company_id=company_id, shares_outstanding=150,
            effective_jalali_date=(1404, 1, 1),
            supersedes_observation_id=original.share_observation_id,
        )


@pytest.mark.parametrize("shares", [-1, 1.5, True, "10"])
def test_manual_share_count_rejects_non_whole_nonnegative_values(share_session, shares):
    session, company_id = share_session
    with pytest.raises(ShareObservationError, match="SHARE_COUNT_INVALID"):
        record_share_observation(
            session, company_id=company_id, shares_outstanding=shares,
            effective_jalali_date=(1404, 1, 1),
        )


def test_manual_share_date_must_be_valid_jalali_and_company_must_exist(share_session):
    session, company_id = share_session
    with pytest.raises(ShareObservationError, match="SHARE_EFFECTIVE_DATE_INVALID"):
        record_share_observation(
            session, company_id=company_id, shares_outstanding=1,
            effective_jalali_date=(1404, 12, 30),
        )
    with pytest.raises(ShareObservationError, match="SHARE_COMPANY_NOT_FOUND_OR_INACTIVE"):
        record_share_observation(
            session, company_id=999, shares_outstanding=1,
            effective_jalali_date=(1404, 1, 1),
        )


def test_manual_share_date_cannot_precede_explicit_software_start(share_session):
    session, company_id = share_session
    with pytest.raises(ShareObservationError, match="SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE"):
        record_share_observation(
            session, company_id=company_id, shares_outstanding=1,
            effective_jalali_date=(1403, 12, 29),
        )


def test_migration_eleven_adds_empty_append_only_canonical_store():
    engine = create_engine("sqlite:///:memory:")
    # Migration 11 creates the canonical share store; upgrade() continues to
    # the current schema head, which also includes migrations 12–15.
    assert MigrationRunner(engine).upgrade() == 15
    tables = set(inspect(engine).get_table_names())
    assert "canonical_share_observations" in tables
    assert "company_software_lifecycle" in tables
    with engine.connect() as connection:
        version = connection.execute(text(
            "SELECT name FROM schema_migrations WHERE version=11"
        )).scalar_one()
        triggers = {row[0] for row in connection.execute(text(
            "SELECT name FROM sqlite_master WHERE type='trigger'"
        ))}
    assert version == "canonical_share_history"
    assert {"trg_share_observations_no_update", "trg_share_observations_no_delete",
            "trg_share_observation_insert_guard", "trg_share_observation_supersedes_guard"}.issubset(triggers)
    assert "share_count_history" in tables and "corporate_actions" in tables
    engine.dispose()


def test_migration_eleven_rejects_in_place_share_update(share_session):
    session, company_id = share_session
    receipt = record_share_observation(
        session, company_id=company_id, shares_outstanding=100,
        effective_jalali_date=(1404, 1, 1),
    )
    with pytest.raises(DBAPIError, match="SHARE_OBSERVATIONS_APPEND_ONLY"):
        session.execute(text(
            "UPDATE canonical_share_observations SET shares_outstanding=200 "
            "WHERE share_observation_id=:id"
        ), {"id": receipt.share_observation_id})


def _insert_observation(session, company_id, shares, effective, recorded, supersedes=None):
    row = CanonicalShareObservation(
        company_id=company_id,
        shares_outstanding=shares,
        effective_jalali_year=effective[0],
        effective_jalali_month=effective[1],
        effective_jalali_day=effective[2],
        recorded_at=recorded,
        supersedes_observation_id=supersedes,
    )
    session.add(row)
    session.flush()
    return row


def _add_april_1404_period(session, company_id):
    period = FinancialPeriod(
        company_id=company_id, period_type="MONTH",
        start_date=date(2025, 3, 21), end_date=date(2025, 4, 20),
        fiscal_year=1404, fiscal_quarter=1, months_length=1, is_ytd=False,
    )
    session.add(period)
    session.flush()
    return period.period_id


def test_pit_reader_hides_correction_until_its_recording_time(share_session):
    session, company_id = share_session
    original = _insert_observation(
        session, company_id, 100, (1404, 1, 1), datetime(2025, 3, 22),
    )
    correction = _insert_observation(
        session, company_id, 120, (1404, 1, 1), datetime(2025, 4, 20),
        supersedes=original.share_observation_id,
    )

    earlier = load_canonical_share_history(
        session, company_id, cutoff=datetime(2025, 4, 10, tzinfo=timezone.utc),
    )
    later = load_canonical_share_history(
        session, company_id, cutoff=datetime(2025, 4, 21, tzinfo=timezone.utc),
    )

    assert [row.share_observation_id for row in earlier.observations] == [original.share_observation_id]
    assert [row.share_observation_id for row in later.observations] == [correction.share_observation_id]


def test_pit_reader_excludes_future_effective_observations(share_session):
    session, company_id = share_session
    _insert_observation(
        session, company_id, 100, (1404, 1, 1), datetime(2025, 3, 22),
    )
    future = _insert_observation(
        session, company_id, 200, (1404, 1, 20), datetime(2025, 3, 23),
    )

    result = load_canonical_share_history(
        session, company_id, cutoff=datetime(2025, 4, 1, tzinfo=timezone.utc),
    )

    assert [row.share_observation_id for row in result.observations] != [future.share_observation_id]
    assert [row.effective_jalali for row in result.observations] == [(1404, 1, 1)]


def test_canonical_weighted_average_uses_half_open_jalali_day_weights_and_provenance(share_session):
    session, company_id = share_session
    period_id = _add_april_1404_period(session, company_id)
    first = _insert_observation(
        session, company_id, 100, (1404, 1, 1), datetime(2025, 3, 22),
    )
    second = _insert_observation(
        session, company_id, 200, (1404, 1, 11), datetime(2025, 3, 31),
    )

    result = load_canonical_weighted_shares(
        session, company_id, forecast_period_id=period_id,
        cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )

    assert result.status == "AVAILABLE"
    assert result.shares == pytest.approx((100 * 10 + 200 * 21) / 31)
    assert {item[0] for item in result.observations_used} == {
        first.share_observation_id, second.share_observation_id,
    }
    assert {ref.source for ref in result.input_refs} == {"canonical_share_history"}
    assert all("canonical_share_observation:" in ref.fact_key for ref in result.input_refs)
    assert result.audit_detail()["total_days"] == 31


def test_canonical_weighted_average_does_not_back_project_first_observation(share_session):
    session, company_id = share_session
    period_id = _add_april_1404_period(session, company_id)
    _insert_observation(
        session, company_id, 100, (1404, 1, 2), datetime(2025, 3, 23),
    )

    result = load_canonical_weighted_shares(
        session, company_id, forecast_period_id=period_id,
        cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )

    assert result.shares is None
    assert result.status == "UNAVAILABLE"
    assert result.reason == "CANONICAL_SHARE_COVERAGE_START_MISSING"


def test_canonical_weighted_average_preserves_zero_and_missing(share_session):
    session, company_id = share_session
    period_id = _add_april_1404_period(session, company_id)
    zero = _insert_observation(
        session, company_id, 0, (1404, 1, 1), datetime(2025, 3, 22),
    )
    available_zero = load_canonical_weighted_shares(
        session, company_id, forecast_period_id=period_id,
        cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )
    assert available_zero.shares == 0
    assert available_zero.observations_used[0][0] == zero.share_observation_id

    empty_engine = create_engine("sqlite:///:memory:")
    MigrationRunner(empty_engine).upgrade()
    with Session(empty_engine) as empty_session:
        industry = Industry(industry_code="BANK", industry_name="Bank")
        empty_session.add(industry)
        empty_session.flush()
        company = Company(ticker="EMP", company_name="Empty", industry_id=industry.industry_id,
                          is_active=True)
        empty_session.add(company)
        empty_session.flush()
        empty_session.add(CompanySoftwareLifecycle(
            company_id=company.company_id, software_use_start_jalali_year=1404,
            software_use_start_jalali_month=1, software_use_start_jalali_day=1,
        ))
        empty_session.flush()
        empty_period_id = _add_april_1404_period(empty_session, company.company_id)
        missing = load_canonical_weighted_shares(
            empty_session, company.company_id, forecast_period_id=empty_period_id,
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        assert missing.shares is None
        assert missing.reason == "CANONICAL_SHARE_COVERAGE_START_MISSING"
    empty_engine.dispose()
