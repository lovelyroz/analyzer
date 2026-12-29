#!/usr/bin/env python3
"""Create and migrate a disposable SQLite candidate from an explicit source.

The source is read-only. All migrations run only against a newly-created
candidate. The tool validates the complete pre-migration lineage ledger and
the exact final ledger for the selected clean or historical-v9 lineage.
"""
from __future__ import annotations

import argparse
import logging
from contextlib import closing
from pathlib import Path
import sqlite3
import sys

from sqlalchemy import create_engine

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

_logger = logging.getLogger("analyzer.cli")

from src.migrations.runner import (
    Migration,
    MigrationRunner,
    _legacy_v9_recovery_migration_list,
    _migration_list,
)
from src.scripts.sqlite_migration_safety import (
    SafetyStop,
    backup_database,
    verify_database,
)


class RehearsalStop(RuntimeError):
    """Raised when source lineage or candidate acceptance checks fail."""


def _migration_sequence(lineage: str):
    if lineage == "clean":
        return tuple(_migration_list())
    if lineage == "historical-v9":
        # The recovery list intentionally contains only v10-v29. Source
        # validation needs the complete historical ledger prefix v1-v9 too.
        clean_prefix = tuple(_migration_list())[:8]
        legacy_v9_marker = Migration(
            9, "codal_excel_source_metadata", lambda _engine: None
        )
        return clean_prefix + (legacy_v9_marker,) + tuple(
            _legacy_v9_recovery_migration_list()
        )
    raise RehearsalStop(f"Unsupported lineage: {lineage}")


def _read_ledger(path: Path) -> tuple[tuple[int, str], ...]:
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as connection:
        connection.execute("PRAGMA query_only=ON")
        tables = {
            row[0] for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='schema_migrations'"
            )
        }
        if "schema_migrations" not in tables:
            raise RehearsalStop("Source has no schema_migrations table; refusing to guess its lineage.")
        return tuple(
            (int(row[0]), str(row[1]))
            for row in connection.execute(
                "SELECT version,name FROM schema_migrations ORDER BY version"
            )
        )


def validate_source_lineage(source: Path, lineage: str) -> tuple[tuple[int, str], ...]:
    sequence = _migration_sequence(lineage)
    expected_names = tuple((item.version, item.name) for item in sequence)
    ledger = _read_ledger(source)
    if not ledger:
        raise RehearsalStop("Source migration ledger is empty.")
    if len(ledger) > len(expected_names) or ledger != expected_names[:len(ledger)]:
        raise RehearsalStop(
            f"Source ledger does not match the selected {lineage} lineage: {ledger!r}"
        )
    if [version for version, _ in ledger] != list(range(1, len(ledger) + 1)):
        raise RehearsalStop("Source migration ledger is not contiguous from version 1.")
    verify_database(source, expected_ledger=ledger)
    return ledger


@service_operation("cli.rehearse_sqlite_migration_candidate.rehearse_candidate")
def rehearse_candidate(source: Path, candidate: Path, *, lineage: str) -> dict[str, object]:
    source = source.resolve()
    candidate = candidate.resolve()
    if source == candidate:
        raise RehearsalStop("Source and candidate paths must be different.")
    if candidate.exists():
        raise RehearsalStop(f"Refusing to overwrite an existing candidate: {candidate}")
    pre_ledger = validate_source_lineage(source, lineage)
    source_report = verify_database(source, expected_ledger=pre_ledger)

    # backup_database reserves a new path and uses SQLite's online backup API.
    candidate.parent.mkdir(parents=True, exist_ok=True)
    backup_database(source, candidate)
    engine = create_engine(f"sqlite:///{candidate.as_posix()}")
    try:
        final_version = MigrationRunner(engine).upgrade()
    finally:
        engine.dispose()

    sequence = _migration_sequence(lineage)
    expected_final = tuple((item.version, item.name) for item in sequence)
    candidate_report = verify_database(candidate, expected_ledger=expected_final)
    if final_version != expected_final[-1][0]:
        raise RehearsalStop(
            f"Runner returned version {final_version}; expected {expected_final[-1][0]}."
        )
    return {
        "lineage": lineage,
        "source": str(source),
        "source_sha256": source_report["sha256"],
        "source_ledger": pre_ledger,
        "candidate": str(candidate),
        "candidate_sha256": candidate_report["sha256"],
        "candidate_ledger": candidate_report["ledger"],
        "final_version": final_version,
        "integrity_check": "ok",
        "foreign_key_check": "empty",
    }


@service_operation("cli.rehearse_sqlite_migration_candidate.main")
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--lineage", required=True, choices=("clean", "historical-v9"))
    args = parser.parse_args(argv)
    result = rehearse_candidate(args.source, args.candidate, lineage=args.lineage)
    for key, value in result.items():
        print(f"{key.upper()}={value}")
    print("CANDIDATE_REHEARSAL=PASS")
    return 0


if __name__ == "__main__":
    configure_logging("cli")
    install_exception_hooks("cli")
    try:
        raise SystemExit(main())
    except (RehearsalStop, SafetyStop, OSError, sqlite3.Error) as exc:
        _logger.error("cli_operation_failed operation=cli.rehearse_sqlite_migration_candidate.main error_type=%s", type(exc).__name__)
        print("CANDIDATE_REHEARSAL=STOP: see sanitized operation log for diagnostics.", file=sys.stderr)
        raise SystemExit(2)
