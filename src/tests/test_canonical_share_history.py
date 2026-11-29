import pytest
from sqlalchemy import create_engine, select
from sqlalchemy import inspect, text
from sqlalchemy.exc import DBAPIError
from sqlalchemy.orm import Session

from src.ingestion.share_history import ShareObservationError, record_share_observation
from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
from src.models.entity import Company, Industry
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


def test_manual_observation_accepts_zero_and_uses_database_utc_timestamp(share_session):
    session, company_id = share_session
    receipt = record_share_observation(
        session, company_id=company_id, shares_outstanding=0,
        effective_jalali_date=(1404, 1, 1),
    )
    assert receipt.shares_outstanding == 0
    assert receipt.effective_jalali_date == (1404, 1, 1)
    assert receipt.recorded_at_utc.endswith("+00:00")
    assert session.get(CanonicalShareObservation, receipt.share_observation_id).recorded_at is not None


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


def test_migration_eleven_adds_empty_append_only_canonical_store():
    engine = create_engine("sqlite:///:memory:")
    assert MigrationRunner(engine).upgrade() == 11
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
