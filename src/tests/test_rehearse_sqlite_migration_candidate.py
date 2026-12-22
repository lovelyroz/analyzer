from __future__ import annotations

from pathlib import Path

import pytest
from sqlalchemy import create_engine

from sqlalchemy import text

from src.migrations import runner as migration_runner
from src.migrations.runner import MigrationRunner
from src.scripts.rehearse_sqlite_migration_candidate import (
    RehearsalStop,
    rehearse_candidate,
)


def test_clean_lineage_candidate_rehearsal_migrates_only_new_candidate(tmp_path):
    source = tmp_path / "source-clean.db"
    candidate = tmp_path / "candidate-clean.db"
    engine = create_engine(f"sqlite:///{source.as_posix()}")
    try:
        assert MigrationRunner(engine).upgrade() == 29
    finally:
        engine.dispose()

    source_before = source.read_bytes()
    result = rehearse_candidate(source, candidate, lineage="clean")

    assert result["final_version"] == 27
    assert result["candidate_ledger"][-1] == (27, "historical_share_effective_dates_before_onboarding")
    assert candidate.is_file()
    assert source.read_bytes() == source_before


def test_historical_v9_v13_source_rehearses_forward_to_v28_on_candidate(tmp_path, monkeypatch):
    source = tmp_path / "source-historical-v9-v13.db"
    candidate = tmp_path / "candidate-historical-v9-v28.db"
    clean_migrations = tuple(migration_runner._migration_list())
    legacy_migrations = tuple(migration_runner._legacy_v9_recovery_migration_list())

    engine = create_engine(f"sqlite:///{source.as_posix()}")
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: clean_migrations[:8])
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
        connection.exec_driver_sql(
            "CREATE TABLE rehearsal_sentinel (sentinel_key TEXT PRIMARY KEY, sentinel_value TEXT NOT NULL)"
        )
        connection.execute(text(
            "INSERT INTO rehearsal_sentinel(sentinel_key,sentinel_value) "
            "VALUES ('historical-v9','preserve')"
        ))

    monkeypatch.setattr(
        migration_runner,
        "_legacy_v9_recovery_migration_list",
        lambda: legacy_migrations[:4],
    )
    assert MigrationRunner(engine).upgrade() == 13
    engine.dispose()

    monkeypatch.setattr(
        migration_runner,
        "_legacy_v9_recovery_migration_list",
        lambda: legacy_migrations,
    )
    source_before = source.read_bytes()
    result = rehearse_candidate(source, candidate, lineage="historical-v9")

    assert result["final_version"] == 28
    assert result["source_ledger"][-1] == (
        13, "valid_jalali_and_derived_input_guards_after_legacy_v9"
    )
    assert result["candidate_ledger"][-1] == (
        28, "historical_share_effective_dates_before_onboarding_after_legacy_v9"
    )
    assert candidate.is_file()
    assert source.read_bytes() == source_before

    candidate_engine = create_engine(f"sqlite:///{candidate.as_posix()}")
    try:
        with candidate_engine.connect() as connection:
            assert connection.execute(text(
                "SELECT sentinel_value FROM rehearsal_sentinel "
                "WHERE sentinel_key='historical-v9'"
            )).scalar_one() == "preserve"
            columns = {
                row[1] for row in connection.exec_driver_sql(
                    "PRAGMA table_info(raw_financial_facts)"
                )
            }
            assert {"source_sheet", "source_column_header"}.issubset(columns)
    finally:
        candidate_engine.dispose()


def test_candidate_rehearsal_refuses_wrong_lineage_without_creating_candidate(tmp_path):
    source = tmp_path / "source-clean.db"
    candidate = tmp_path / "candidate.db"
    engine = create_engine(f"sqlite:///{source.as_posix()}")
    try:
        assert MigrationRunner(engine).upgrade() == 29
    finally:
        engine.dispose()

    with pytest.raises(RehearsalStop, match="does not match"):
        rehearse_candidate(source, candidate, lineage="historical-v9")

    assert not candidate.exists()


def test_candidate_rehearsal_refuses_existing_destination(tmp_path):
    source = tmp_path / "source-clean.db"
    candidate = tmp_path / "candidate.db"
    engine = create_engine(f"sqlite:///{source.as_posix()}")
    try:
        assert MigrationRunner(engine).upgrade() == 29
    finally:
        engine.dispose()
    candidate.write_bytes(b"preserve-me")

    with pytest.raises(RehearsalStop, match="overwrite"):
        rehearse_candidate(source, candidate, lineage="clean")

    assert candidate.read_bytes() == b"preserve-me"
