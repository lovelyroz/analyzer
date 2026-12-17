import pytest
from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError

from src.migrations.runner import _apply_industry_catalog_seed_history_connection

from src.core.database import Base
from src.models.entity import Industry
from src.models.normalized import FinancialMetric
from src.scripts import seed_data


def _session_factory():
    engine = create_engine("sqlite:///:memory:")
    tables = [
        table for table in Base.metadata.sorted_tables
        if table.name in {"industries", "financial_metrics"}
    ]
    Base.metadata.create_all(bind=engine, tables=tables)
    with engine.begin() as connection:
        _apply_industry_catalog_seed_history_connection(connection)
    return engine, sessionmaker(bind=engine)


def test_locked_industry_seed_is_versioned_and_idempotent(monkeypatch):
    engine, session_factory = _session_factory()
    monkeypatch.setattr(seed_data, "SessionLocal", session_factory)

    seed_data.seed_initial_data()
    with session_factory() as session:
        first = {
            row.industry_code: row.industry_name
            for row in session.query(Industry).all()
        }
        metric_count = session.query(FinancialMetric).count()
        history = session.query(seed_data.IndustryCatalogSeedHistory).one()
        assert history.seed_version == 1
        assert history.catalog_name == "INDUSTRY"
        assert history.definition_sha256 == seed_data._industry_seed_definition_sha256()
        first_hash = history.definition_sha256

    seed_data.seed_initial_data()
    with session_factory() as session:
        second = {
            row.industry_code: row.industry_name
            for row in session.query(Industry).all()
        }
        assert second == first
        assert len(second) == 7
        assert session.query(FinancialMetric).count() == metric_count == 8
        history = session.query(seed_data.IndustryCatalogSeedHistory).one()
        assert history.definition_sha256 == first_hash

    assert seed_data.INDUSTRY_CATALOG_SEED_VERSION == 1
    with engine.begin() as connection:
        with pytest.raises(IntegrityError, match="INDUSTRY_SEED_HISTORY_IMMUTABLE"):
            connection.exec_driver_sql(
                "UPDATE industry_catalog_seed_history SET definition_sha256 = '" + "0" * 64 + "' WHERE seed_version=1"
            )
        with pytest.raises(IntegrityError, match="INDUSTRY_SEED_HISTORY_IMMUTABLE"):
            connection.exec_driver_sql(
                "DELETE FROM industry_catalog_seed_history WHERE seed_version=1"
            )
    engine.dispose()


def test_locked_industry_seed_fails_closed_on_approved_code_drift(monkeypatch):
    engine, session_factory = _session_factory()
    with session_factory() as session:
        session.add(Industry(
            industry_code="BANK",
            industry_name="Unapproved bank label",
        ))
        session.commit()

    monkeypatch.setattr(seed_data, "SessionLocal", session_factory)

    with pytest.raises(RuntimeError, match="INDUSTRY_CATALOG_SEED_DRIFT"):
        seed_data.seed_initial_data()

    with session_factory() as session:
        rows = session.query(Industry).all()
        assert len(rows) == 1
        assert rows[0].industry_code == "BANK"
        assert rows[0].industry_name == "Unapproved bank label"
        assert session.query(FinancialMetric).count() == 0

    engine.dispose()



def test_seed_rejects_persisted_definition_hash_drift(monkeypatch):
    engine, session_factory = _session_factory()
    with session_factory() as session:
        session.add(seed_data.IndustryCatalogSeedHistory(
            seed_version=1,
            catalog_name="INDUSTRY",
            definition_sha256="0" * 64,
        ))
        session.commit()
    monkeypatch.setattr(seed_data, "SessionLocal", session_factory)

    with pytest.raises(RuntimeError, match="INDUSTRY_CATALOG_SEED_HISTORY_DRIFT"):
        seed_data.seed_initial_data()

    with session_factory() as session:
        assert session.query(Industry).count() == 0
        assert session.query(FinancialMetric).count() == 0
    engine.dispose()


def test_seed_rejects_database_seed_version_ahead_of_code(monkeypatch):
    engine, session_factory = _session_factory()
    with session_factory() as session:
        session.add(seed_data.IndustryCatalogSeedHistory(
            seed_version=seed_data.INDUSTRY_CATALOG_SEED_VERSION + 1,
            catalog_name="INDUSTRY",
            definition_sha256="1" * 64,
        ))
        session.commit()
    monkeypatch.setattr(seed_data, "SessionLocal", session_factory)

    with pytest.raises(RuntimeError, match="INDUSTRY_CATALOG_SEED_VERSION_AHEAD"):
        seed_data.seed_initial_data()
    engine.dispose()


def test_seed_history_rejects_non_monotonic_version_insert():
    engine, session_factory = _session_factory()
    with session_factory() as session:
        session.add(seed_data.IndustryCatalogSeedHistory(
            seed_version=2,
            catalog_name="INDUSTRY",
            definition_sha256="2" * 64,
        ))
        session.commit()

    with engine.begin() as connection:
        with pytest.raises(IntegrityError, match="INDUSTRY_SEED_HISTORY_NON_MONOTONIC"):
            connection.exec_driver_sql(
                "INSERT INTO industry_catalog_seed_history "
                "(seed_version,catalog_name,definition_sha256,applied_at) "
                "VALUES (1,'INDUSTRY','" + "1" * 64 + "',CURRENT_TIMESTAMP)"
            )
    engine.dispose()


def test_seed_rejects_non_contiguous_persisted_history(monkeypatch):
    engine, session_factory = _session_factory()
    monkeypatch.setattr(seed_data, "INDUSTRY_CATALOG_SEED_VERSION", 2)
    with session_factory() as session:
        session.add(seed_data.IndustryCatalogSeedHistory(
            seed_version=2,
            catalog_name="INDUSTRY",
            definition_sha256=seed_data._industry_seed_definition_sha256(),
        ))
        session.commit()
    monkeypatch.setattr(seed_data, "SessionLocal", session_factory)

    with pytest.raises(RuntimeError, match="INDUSTRY_CATALOG_SEED_HISTORY_GAP"):
        seed_data.seed_initial_data()
    engine.dispose()


def test_locked_industry_seed_fails_closed_on_unapproved_code(monkeypatch):
    engine, session_factory = _session_factory()
    with session_factory() as session:
        session.add(Industry(
            industry_code="UNAPPROVED",
            industry_name="Unapproved industry",
        ))
        session.commit()
    monkeypatch.setattr(seed_data, "SessionLocal", session_factory)

    with pytest.raises(RuntimeError, match="INDUSTRY_CATALOG_SEED_UNAPPROVED_CODE"):
        seed_data.seed_initial_data()

    with session_factory() as session:
        assert session.query(Industry).count() == 1
        assert session.query(FinancialMetric).count() == 0
        assert session.query(seed_data.IndustryCatalogSeedHistory).count() == 0
    engine.dispose()



def test_metadata_bootstrap_does_not_create_migration_managed_seed_history(monkeypatch):
    from src.scripts import init_db as init_db_script

    engine = create_engine("sqlite:///:memory:")
    monkeypatch.setattr(init_db_script, "engine", engine)

    init_db_script.init_db()

    tables = set(inspect(engine).get_table_names())
    assert "industries" in tables
    assert "companies" in tables
    assert "industry_catalog_seed_history" not in tables
    engine.dispose()


def test_seed_refuses_metadata_only_history_table_without_migration_triggers(monkeypatch):
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(
        bind=engine,
        tables=[seed_data.IndustryCatalogSeedHistory.__table__],
    )
    monkeypatch.setattr(seed_data, "SessionLocal", sessionmaker(bind=engine))

    with pytest.raises(RuntimeError, match="INDUSTRY_SEED_HISTORY_MIGRATION_REQUIRED"):
        seed_data.seed_initial_data()
    engine.dispose()


def test_seed_refuses_replaced_history_trigger_body(monkeypatch):
    engine, session_factory = _session_factory()
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "DROP TRIGGER trg_industry_catalog_seed_history_no_update"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER trg_industry_catalog_seed_history_no_update "
            "BEFORE UPDATE ON industry_catalog_seed_history "
            "BEGIN SELECT 1; END"
        )
    monkeypatch.setattr(seed_data, "SessionLocal", session_factory)

    with pytest.raises(RuntimeError, match="INDUSTRY_SEED_HISTORY_MIGRATION_REQUIRED"):
        seed_data.seed_initial_data()
    with session_factory() as session:
        assert session.query(Industry).count() == 0
        assert session.query(FinancialMetric).count() == 0
        assert session.query(seed_data.IndustryCatalogSeedHistory).count() == 0
    engine.dispose()
