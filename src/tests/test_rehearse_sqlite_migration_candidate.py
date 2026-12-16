from __future__ import annotations

from pathlib import Path

import pytest
from sqlalchemy import create_engine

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
        assert MigrationRunner(engine).upgrade() == 19
    finally:
        engine.dispose()

    source_before = source.read_bytes()
    result = rehearse_candidate(source, candidate, lineage="clean")

    assert result["final_version"] == 19
    assert result["candidate_ledger"][-1] == (19, "nullable_check_integrity_guards")
    assert candidate.is_file()
    assert source.read_bytes() == source_before


def test_candidate_rehearsal_refuses_wrong_lineage_without_creating_candidate(tmp_path):
    source = tmp_path / "source-clean.db"
    candidate = tmp_path / "candidate.db"
    engine = create_engine(f"sqlite:///{source.as_posix()}")
    try:
        assert MigrationRunner(engine).upgrade() == 19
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
        assert MigrationRunner(engine).upgrade() == 19
    finally:
        engine.dispose()
    candidate.write_bytes(b"preserve-me")

    with pytest.raises(RehearsalStop, match="overwrite"):
        rehearse_candidate(source, candidate, lineage="clean")

    assert candidate.read_bytes() == b"preserve-me"
