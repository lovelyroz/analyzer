"""Migration lineage tests for historical v9 recovery.

All tests use disposable SQLite databases. No configured application database is used.
"""

import pytest
from sqlalchemy import create_engine, inspect, text

from src.migrations import runner as migration_runner
from src.migrations.runner import MigrationRunner


def test_historical_v9_metadata_lineage_continues_forward_without_losing_columns(
    tmp_path, monkeypatch,
):
    engine = create_engine(f"sqlite:///{tmp_path / 'legacy_v9.sqlite'}")
    current = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: current[:8])

    assert MigrationRunner(engine).upgrade() == 8
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
        )
        connection.exec_driver_sql(
            "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
        )
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
        ))

    monkeypatch.setattr(migration_runner, "_migration_list", lambda: current)
    assert MigrationRunner(engine).upgrade() == 13
    assert MigrationRunner(engine).upgrade() == 13

    with engine.connect() as connection:
        ledger = connection.execute(text(
            "SELECT version,name FROM schema_migrations ORDER BY version"
        )).all()
        raw_columns = {column["name"] for column in inspect(connection).get_columns(
            "raw_financial_facts"
        )}
        assert connection.execute(text(
            "SELECT COUNT(*) FROM raw_financial_facts"
        )).scalar_one() == 0

    assert ledger[8] == (9, "codal_excel_source_metadata")
    assert ledger[9:] == [
        (10, "canonical_jalali_excel_writer_after_legacy_v9"),
        (11, "market_fx_approval_scope_schema_after_legacy_v9"),
        (12, "canonical_share_history_after_legacy_v9"),
        (13, "valid_jalali_and_derived_input_guards_after_legacy_v9"),
    ]
    assert {"source_sheet", "source_column_header"}.issubset(raw_columns)
    assert {
        "canonical_approvals",
        "canonical_fact_provenance",
        "canonical_share_observations",
        "company_software_lifecycle",
    }.issubset(set(inspect(engine).get_table_names()))
    engine.dispose()


def test_unknown_historical_v9_lineage_fails_closed(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'unknown_v9.sqlite'}")
    current = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: current[:8])
    assert MigrationRunner(engine).upgrade() == 8
    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (9,'unrecognized_migration','2026-11-07 11:15:36')"
        ))

    monkeypatch.setattr(migration_runner, "_migration_list", lambda: current)
    with pytest.raises(RuntimeError, match="Migration 9 history is unknown"):
        MigrationRunner(engine).upgrade()

    with engine.connect() as connection:
        assert connection.execute(text(
            "SELECT MAX(version) FROM schema_migrations"
        )).scalar_one() == 9
    engine.dispose()


def test_clean_install_lineage_remains_at_version_12(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
    assert MigrationRunner(engine).upgrade() == 12
    with engine.connect() as connection:
        ledger = connection.execute(text(
            "SELECT version,name FROM schema_migrations ORDER BY version"
        )).all()
    assert ledger[-1] == (12, "valid_jalali_and_derived_input_guards")
    assert len(ledger) == 12
    engine.dispose()
