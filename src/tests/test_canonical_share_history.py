from datetime import date, datetime, timedelta, timezone

import pytest
from sqlalchemy import create_engine, event, select
from sqlalchemy import inspect, text
from sqlalchemy.exc import DBAPIError, IntegrityError
from sqlalchemy.orm import Session

from src.ingestion.share_history import (
    ShareObservationError, record_share_observation, void_share_observation,
)
from src.ingestion import share_history as share_history_service
from src.forecast.canonical_adapter import load_canonical_weighted_shares
from src.forecast.canonical_queries import load_canonical_share_history
from src.forecast.service import _load_manual_share_base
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


def test_voided_terminal_share_observation_is_excluded_but_audited(share_session):
    session, company_id = share_session
    receipt = record_share_observation(
        session, company_id=company_id, shares_outstanding=1250,
        effective_jalali_date=(1404, 1, 1),
        recorded_by="test-operator", change_reason="initial entry",
    )
    row = void_share_observation(
        session, company_id=company_id,
        observation_id=receipt.share_observation_id,
        voided_by="test-operator", reason="entered against wrong source",
    )
    assert row.voided_by == "test-operator"
    assert row.void_reason == "entered against wrong source"
    assert row.voided_at is not None

    cutoff = datetime.now(timezone.utc) + timedelta(seconds=1)
    history = load_canonical_share_history(session, company_id, cutoff=cutoff)
    assert history.observations == ()

    replacement = record_share_observation(
        session, company_id=company_id, shares_outstanding=1400,
        effective_jalali_date=(1404, 1, 1),
        recorded_by="test-operator", change_reason="replacement after void",
        supersedes_observation_id=receipt.share_observation_id,
    )
    history = load_canonical_share_history(
        session, company_id,
        cutoff=datetime.fromisoformat(replacement.recorded_at_utc) + timedelta(seconds=1),
    )
    assert len(history.observations) == 1
    assert history.observations[0].shares_outstanding == 1400


def test_share_observation_cannot_be_voided_twice_or_after_supersession(share_session):
    session, company_id = share_session
    original = record_share_observation(
        session, company_id=company_id, shares_outstanding=1250,
        effective_jalali_date=(1404, 1, 1),
        recorded_by="test-operator", change_reason="initial entry",
    )
    record_share_observation(
        session, company_id=company_id, shares_outstanding=1300,
        effective_jalali_date=(1404, 1, 1),
        recorded_by="test-operator", change_reason="correction",
        supersedes_observation_id=original.share_observation_id,
    )
    with pytest.raises(ShareObservationError, match="SHARE_OBSERVATION_ALREADY_SUPERSEDED"):
        void_share_observation(
            session, company_id=company_id,
            observation_id=original.share_observation_id,
            voided_by="test-operator", reason="should not void predecessor",
        )


def test_default_stage5_share_reader_uses_manual_canonical_history(share_session):
    import jdatetime

    session, company_id = share_session
    start = jdatetime.date(1404, 1, 1).togregorian()
    end = jdatetime.date(1404, 3, 31).togregorian()
    period = FinancialPeriod(
        company_id=company_id, period_type="QUARTER",
        start_date=start, end_date=end, fiscal_year=1404,
        fiscal_quarter=1, months_length=3, is_ytd=False,
    )
    session.add(period)
    session.flush()
    receipt = record_share_observation(
        session, company_id=company_id, shares_outstanding=1250,
        effective_jalali_date=(1404, 1, 1),
        recorded_by="test-operator", change_reason="test entry",
    )

    cutoff = datetime.fromisoformat(receipt.recorded_at_utc) + timedelta(seconds=1)
    result = _load_manual_share_base(
        session, company_id, period.period_id, cutoff,
    )

    assert result is not None
    assert result.status == "AVAILABLE"
    assert result.shares == 1250
    assert result.observations_used[0][2] == 1250
    assert result.input_refs[0].source == "canonical_share_history"


def test_share_observation_integrity_conflict_preserves_caller_transaction(
        share_session, monkeypatch):
    session, company_id = share_session
    unrelated = Industry(industry_code="OTHER", industry_name="Other")
    session.add(unrelated)
    original_flush = session.flush

    def fail_observation_flush(*args, **kwargs):
        if any(isinstance(row, CanonicalShareObservation) for row in session.new):
            raise IntegrityError("simulated unique conflict", {}, Exception("duplicate"))
        return original_flush(*args, **kwargs)

    monkeypatch.setattr(session, "flush", fail_observation_flush)
    with pytest.raises(ShareObservationError, match="SHARE_OBSERVATION_CONFLICT"):
        record_share_observation(
            session, company_id=company_id, shares_outstanding=1250,
            effective_jalali_date=(1404, 1, 1),
            recorded_by="test-operator", change_reason="test entry",
        )

    assert session.in_transaction()
    assert session.scalar(select(Industry).where(Industry.industry_code == "OTHER")) is not None
    assert session.scalar(select(CanonicalShareObservation.share_observation_id)) is None


def test_share_observation_does_not_translate_unrelated_caller_flush_failure(
        share_session, monkeypatch):
    session, company_id = share_session
    # Keep both get() calls on the identity map and suppress query autoflush so
    # the service's explicit pre-savepoint flush is the failing boundary.
    company = session.get(Company, company_id)
    lifecycle = session.get(CompanySoftwareLifecycle, company_id)
    assert company is not None and lifecycle is not None
    original_scalar = session.scalar

    def scalar_without_autoflush(statement, *args, **kwargs):
        with session.no_autoflush:
            return original_scalar(statement, *args, **kwargs)

    monkeypatch.setattr(session, "scalar", scalar_without_autoflush)
    # Existing BANK makes this pending caller row violate the Industry unique
    # key. The explicit flush must propagate the original IntegrityError before
    # the service enters its ShareObservation conflict handler.
    session.add(Industry(industry_code="BANK", industry_name="Duplicate bank"))

    with pytest.raises(IntegrityError):
        record_share_observation(
            session, company_id=company_id, shares_outstanding=1250,
            effective_jalali_date=(1404, 1, 1),
            recorded_by="test-operator", change_reason="test entry",
        )

    assert not session.is_active
    session.rollback()


def test_default_stage5_share_reader_does_not_fall_back_when_manual_coverage_is_missing(
        share_session):
    import jdatetime

    session, company_id = share_session
    start = jdatetime.date(1404, 1, 1).togregorian()
    end = jdatetime.date(1404, 1, 31).togregorian()
    period = FinancialPeriod(
        company_id=company_id, period_type="MONTH",
        start_date=start, end_date=end, fiscal_year=1404,
        fiscal_quarter=None, months_length=1, is_ytd=False,
    )
    session.add(period)
    session.flush()
    receipt = record_share_observation(
        session, company_id=company_id, shares_outstanding=1250,
        effective_jalali_date=(1404, 2, 1),
        recorded_by="test-operator", change_reason="test entry",
    )
    cutoff = datetime.fromisoformat(receipt.recorded_at_utc) + timedelta(seconds=1)

    result = _load_manual_share_base(
        session, company_id, period.period_id, cutoff,
    )

    assert result is not None
    assert result.status == "UNAVAILABLE"
    assert result.reason == "CANONICAL_SHARE_COVERAGE_START_MISSING"


def test_default_stage5_share_reader_does_not_select_future_recorded_history(
        share_session):
    session, company_id = share_session
    receipt = record_share_observation(
        session, company_id=company_id, shares_outstanding=1250,
        effective_jalali_date=(1404, 1, 1),
        recorded_by="test-operator", change_reason="test entry",
    )
    before_recorded = datetime.fromisoformat(receipt.recorded_at_utc) - timedelta(seconds=1)

    assert _load_manual_share_base(
        session, company_id, 999, before_recorded,
    ) is None


def test_default_stage5_share_reader_keeps_legacy_mode_without_visible_manual_history(
        share_session):
    session, company_id = share_session
    # No canonical observation means legacy ShareCountHistory remains eligible;
    # no forecast-period lookup is needed on this compatibility path.
    assert _load_manual_share_base(
        session, company_id, 999,
        datetime(2025, 7, 1, tzinfo=timezone.utc),
    ) is None


def test_manual_observation_accepts_zero_and_uses_server_utc_timestamp(share_session):
    session, company_id = share_session
    receipt = record_share_observation(
        session, company_id=company_id, shares_outstanding=0,
        effective_jalali_date=(1404, 1, 1),
        recorded_by="test-operator", change_reason="test entry",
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
        recorded_by="test-operator", change_reason="test entry",
    )
    correction = record_share_observation(
        session, company_id=company_id, shares_outstanding=120,
        effective_jalali_date=(1404, 1, 1),
        recorded_by="test-operator", change_reason="test entry",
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
        recorded_by="test-operator", change_reason="test entry",
    )
    correction = record_share_observation(
        session, company_id=company_id, shares_outstanding=120,
        effective_jalali_date=(1404, 1, 1),
        recorded_by="test-operator", change_reason="test entry",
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
            recorded_by="test-operator", change_reason="test entry",
            supersedes_observation_id=original.share_observation_id,
        )


@pytest.mark.parametrize("shares", [-1, 1.5, True, "10"])
def test_manual_share_count_rejects_non_whole_nonnegative_values(share_session, shares):
    session, company_id = share_session
    with pytest.raises(ShareObservationError, match="SHARE_COUNT_INVALID"):
        record_share_observation(
            session, company_id=company_id, shares_outstanding=shares,
            effective_jalali_date=(1404, 1, 1),
            recorded_by="test-operator", change_reason="test entry",
        )


def test_manual_share_date_must_be_valid_jalali_and_company_must_exist(share_session):
    session, company_id = share_session
    with pytest.raises(ShareObservationError, match="SHARE_EFFECTIVE_DATE_INVALID"):
        record_share_observation(
            session, company_id=company_id, shares_outstanding=1,
            effective_jalali_date=(1404, 12, 30),
            recorded_by="test-operator", change_reason="test entry",
        )
    with pytest.raises(ShareObservationError, match="SHARE_COMPANY_NOT_FOUND_OR_INACTIVE"):
        record_share_observation(
            session, company_id=999, shares_outstanding=1,
            effective_jalali_date=(1404, 1, 1),
            recorded_by="test-operator", change_reason="test entry",
        )


def test_manual_share_date_may_precede_explicit_software_start(share_session):
    session, company_id = share_session
    receipt = record_share_observation(
        session, company_id=company_id, shares_outstanding=1,
        effective_jalali_date=(1403, 12, 29),
        recorded_by="test-operator", change_reason="historical baseline",
    )
    assert receipt.effective_jalali_date == (1403, 12, 29)


def test_migration_eleven_adds_empty_append_only_canonical_store():
    engine = create_engine("sqlite:///:memory:")
    # Migration 11 creates the canonical share store; upgrade() continues to
    # the current clean-install schema head, which includes migrations 12–30.
    assert MigrationRunner(engine).upgrade() == 30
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
    assert {"trg_share_observations_audited_void_only", "trg_share_observations_no_delete",
            "trg_share_observation_insert_guard", "trg_share_observation_supersedes_guard"}.issubset(triggers)
    assert "share_count_history" in tables and "corporate_actions" in tables
    assert {"recorded_by", "change_reason"}.issubset(
        {column["name"] for column in inspect(engine).get_columns("canonical_share_observations")}
    )
    assert "trg_share_observation_manual_audit_required" in triggers
    engine.dispose()


def test_migration_eleven_rejects_in_place_share_update(share_session):
    session, company_id = share_session
    receipt = record_share_observation(
        session, company_id=company_id, shares_outstanding=100,
        effective_jalali_date=(1404, 1, 1),
        recorded_by="test-operator", change_reason="test entry",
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
        recorded_by="test-operator",
        change_reason="test observation",
        supersedes_observation_id=supersedes,
    )
    session.add(row)
    session.flush()
    return row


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
    first = _insert_observation(
        session, company_id, 100, (1404, 1, 1), datetime(2025, 3, 22),
    )
    second = _insert_observation(
        session, company_id, 200, (1404, 1, 11), datetime(2025, 3, 31),
    )

    result = load_canonical_weighted_shares(
        session, company_id,
        target_period_start_jalali=(1404, 1, 1),
        target_period_end_jalali=(1404, 1, 31),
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
    _insert_observation(
        session, company_id, 100, (1404, 1, 2), datetime(2025, 3, 23),
    )

    result = load_canonical_weighted_shares(
        session, company_id,
        target_period_start_jalali=(1404, 1, 1),
        target_period_end_jalali=(1404, 1, 31),
        cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )

    assert result.shares is None
    assert result.status == "UNAVAILABLE"
    assert result.reason == "CANONICAL_SHARE_COVERAGE_START_MISSING"


def test_canonical_weighted_average_preserves_zero_and_missing(share_session):
    session, company_id = share_session
    zero = _insert_observation(
        session, company_id, 0, (1404, 1, 1), datetime(2025, 3, 22),
    )
    available_zero = load_canonical_weighted_shares(
        session, company_id,
        target_period_start_jalali=(1404, 1, 1),
        target_period_end_jalali=(1404, 1, 31),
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
        missing = load_canonical_weighted_shares(
            empty_session, company.company_id,
            target_period_start_jalali=(1404, 1, 1),
            target_period_end_jalali=(1404, 1, 31),
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        assert missing.shares is None
        assert missing.reason == "CANONICAL_SHARE_COVERAGE_START_MISSING"
    empty_engine.dispose()


def test_canonical_weighted_shares_ignore_mismatched_legacy_period(share_session):
    session, company_id = share_session
    session.add(FinancialPeriod(
        company_id=company_id, period_type="MONTH",
        start_date=date(2025, 4, 21), end_date=date(2025, 5, 21),
        fiscal_year=1404, fiscal_quarter=1, months_length=1, is_ytd=False,
    ))
    session.flush()
    _insert_observation(session, company_id, 100, (1404, 1, 1), datetime(2025, 3, 22))
    _insert_observation(session, company_id, 200, (1404, 1, 11), datetime(2025, 3, 31))

    def reject_legacy_period_read(_conn, _cursor, statement, _parameters, _context, _many):
        assert "financial_period" not in statement.lower()

    bind = session.get_bind()
    event.listen(bind, "before_cursor_execute", reject_legacy_period_read)
    try:
        result = load_canonical_weighted_shares(
            session, company_id,
            target_period_start_jalali=(1404, 1, 1),
            target_period_end_jalali=(1404, 1, 31),
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
    finally:
        event.remove(bind, "before_cursor_execute", reject_legacy_period_read)

    assert result.status == "AVAILABLE"
    assert result.window_start_jalali == (1404, 1, 1)
    assert result.window_end_jalali == (1404, 1, 31)
    assert result.shares == pytest.approx((100 * 10 + 200 * 21) / 31)


def test_canonical_weighted_shares_fail_closed_when_target_dates_are_missing(share_session):
    session, company_id = share_session
    for start, end in ((None, (1404, 1, 31)), ((1404, 1, 1), None), (None, None)):
        result = load_canonical_weighted_shares(
            session, company_id,
            target_period_start_jalali=start,
            target_period_end_jalali=end,
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        assert result.status == "UNAVAILABLE"
        assert result.reason == "CANONICAL_SHARE_TARGET_PERIOD_MISSING"


def test_canonical_weighted_shares_fail_closed_for_invalid_jalali_dates(share_session):
    session, company_id = share_session
    for start, end in (
        ((1404, 12, 30), (1404, 12, 30)),
        ((1404, 1, 1), (1404, 12, 30)),
    ):
        result = load_canonical_weighted_shares(
            session, company_id,
            target_period_start_jalali=start,
            target_period_end_jalali=end,
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        assert result.status == "UNAVAILABLE"
        assert result.reason == "CANONICAL_SHARE_TARGET_PERIOD_INVALID"


def test_canonical_weighted_shares_fail_closed_when_start_follows_end(share_session):
    session, company_id = share_session
    result = load_canonical_weighted_shares(
        session, company_id,
        target_period_start_jalali=(1404, 2, 1),
        target_period_end_jalali=(1404, 1, 31),
        cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )
    assert result.status == "UNAVAILABLE"
    assert result.reason == "CANONICAL_SHARE_TARGET_PERIOD_REVERSED"


def test_migration_22_rejects_new_observations_without_manual_audit_fields(share_session):
    from sqlalchemy.exc import IntegrityError

    session, company_id = share_session
    row = CanonicalShareObservation(
        company_id=company_id, shares_outstanding=100,
        effective_jalali_year=1404, effective_jalali_month=1,
        effective_jalali_day=1,
    )
    session.add(row)
    with pytest.raises(IntegrityError, match="SHARE_OBSERVATION_AUDIT_REQUIRED"):
        session.flush()
    session.rollback()


def test_manual_share_service_requires_operator_and_reason(share_session):
    session, company_id = share_session
    with pytest.raises(ShareObservationError, match="SHARE_RECORDED_BY_REQUIRED"):
        record_share_observation(
            session, company_id=company_id, shares_outstanding=100,
            effective_jalali_date=(1404, 1, 1), recorded_by=" ",
            change_reason="valid reason",
        )
    with pytest.raises(ShareObservationError, match="SHARE_CHANGE_REASON_REQUIRED"):
        record_share_observation(
            session, company_id=company_id, shares_outstanding=100,
            effective_jalali_date=(1404, 1, 1), recorded_by="operator",
            change_reason=" ",
        )
