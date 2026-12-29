#!/usr/bin/env python3
"""Create and migrate a disposable candidate from the verified historical-v9 copy.

The input recovery_working.db is read-only. The repository database and original
backup are read-only. Migrations are applied only to a newly created candidate.
No candidate is created unless --apply is supplied.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import sqlite3
import sys

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation
from datetime import datetime

EXPECTED_WORKING_SHA256 = "3c0c1480685f6874ae4a5c2d2ee625f51a370c0e89bffa5978607eb50ff86cfd"
EXPECTED_MAIN_SHA256 = "b404232e77d9c73ea5fcadcadf6919fbfaec5247d862b7ac7deb7a1605e1b5a8"
EXPECTED_BACKUP_SHA256 = EXPECTED_WORKING_SHA256
EXPECTED_LEDGER = [
    (1, "baseline_schema"),
    (2, "mapping_and_derived_schema"),
    (3, "normalized_fact_multi_source_provenance"),
    (4, "one_current_report_version"),
    (5, "market_daily_jalali_components"),
    (6, "fx_rates_jalali_components"),
    (7, "forecast_version_repository"),
    (8, "remove_forecast_output_persistence"),
    (9, "codal_excel_source_metadata"),
]
EXPECTED_FINAL_LEDGER = EXPECTED_LEDGER + [
    (10, "canonical_jalali_excel_writer_after_legacy_v9"),
    (11, "market_fx_approval_scope_schema_after_legacy_v9"),
    (12, "canonical_share_history_after_legacy_v9"),
    (13, "valid_jalali_and_derived_input_guards_after_legacy_v9"),
]


class RecoveryStop(RuntimeError):
    pass


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def open_ro(path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA query_only=ON")
    return conn


def verify_db(path: Path, expected_ledger: list[tuple[int, str]]) -> None:
    with open_ro(path) as conn:
        integrity = [row[0] for row in conn.execute("PRAGMA integrity_check")]
        if integrity != ["ok"]:
            raise RecoveryStop(f"Integrity check failed for {path}: {integrity}")
        fk = conn.execute("PRAGMA foreign_key_check").fetchall()
        if fk:
            raise RecoveryStop(f"Foreign-key violations in {path}: {fk[:5]}")
        ledger = [tuple(row) for row in conn.execute(
            "SELECT version,name FROM schema_migrations ORDER BY version"
        )]
        if ledger != expected_ledger:
            raise RecoveryStop(f"Unexpected migration ledger in {path}: {ledger!r}")


def table_snapshot(path: Path) -> dict[str, tuple[int, str, tuple[str, ...]]]:
    result = {}
    with open_ro(path) as conn:
        tables = [row[0] for row in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' "
            "AND name <> 'schema_migrations' ORDER BY name"
        )]
        for table in tables:
            quoted_table = '"' + table.replace('"', '""') + '"'
            columns = tuple(row[1] for row in conn.execute(f"PRAGMA table_info({quoted_table})"))
            quoted_columns = ", ".join('"' + col.replace('"', '""') + '"' for col in columns)
            rows = conn.execute(f"SELECT {quoted_columns} FROM {quoted_table}").fetchall()
            normalized = sorted(repr(tuple(row)) for row in rows)
            digest = hashlib.sha256("\\n".join(normalized).encode("utf-8")).hexdigest()
            result[table] = (len(rows), digest, columns)
    return result


def copy_sqlite(source: Path, destination: Path) -> None:
    fd = __import__("os").open(destination, __import__("os").O_CREAT | __import__("os").O_EXCL | __import__("os").O_WRONLY, 0o600)
    __import__("os").close(fd)
    with open_ro(source) as src:
        dst = sqlite3.connect(destination)
        try:
            src.backup(dst)
            dst.commit()
        finally:
            dst.close()


@service_operation("cli.recover_historical_v9_database.main")
def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--working-copy", type=Path, default=Path("D:/migration-staging/recovery_working.db"))
    parser.add_argument("--candidate-dir", type=Path, default=Path("D:/migration-staging"))
    parser.add_argument("--apply", action="store_true", help="Create a new candidate and apply migrations 10-13.")
    args = parser.parse_args()

    repo = Path(__file__).resolve().parents[2]
    working = args.working_copy.resolve()
    candidate_dir = args.candidate_dir.resolve()
    main_db = (repo / "tehran_stock.db").resolve()
    backup = (repo / "tehran_stock_before_migration9_cleanup_20261118_152253.db").resolve()

    if not working.is_file() or not candidate_dir.is_dir():
        raise RecoveryStop("Working copy or candidate directory does not exist.")
    if working == main_db or working == backup:
        raise RecoveryStop("The working-copy path points to a protected database.")
    if candidate_dir == repo or repo in candidate_dir.parents:
        raise RecoveryStop("Candidate directory must be outside the repository.")

    protected_before = {
        main_db: sha256_file(main_db),
        backup: sha256_file(backup),
        working: sha256_file(working),
    }
    if protected_before[main_db] != EXPECTED_MAIN_SHA256:
        raise RecoveryStop(f"Main database fingerprint changed: {protected_before[main_db]}")
    if protected_before[backup] != EXPECTED_BACKUP_SHA256:
        raise RecoveryStop(f"Original backup fingerprint changed: {protected_before[backup]}")
    if protected_before[working] != EXPECTED_WORKING_SHA256:
        raise RecoveryStop(f"Working-copy fingerprint changed: {protected_before[working]}")

    verify_db(working, EXPECTED_LEDGER)
    before_snapshot = table_snapshot(working)
    if before_snapshot.get("raw_financial_facts", (0, "", ()))[0] != 505:
        raise RecoveryStop("Expected exactly 505 raw financial facts.")
    raw_columns = set(before_snapshot["raw_financial_facts"][2])
    if not {"source_sheet", "source_column_header"}.issubset(raw_columns):
        raise RecoveryStop("Historical raw-fact source metadata columns are missing.")

    print(f"WORKING_COPY_SHA256={protected_before[working]}")
    print(f"MAIN_DB_SHA256={protected_before[main_db]}")
    print(f"ORIGINAL_BACKUP_SHA256={protected_before[backup]}")
    print("WORKING_COPY_LEDGER=1..9 (historical codal_excel_source_metadata)")
    print("RAW_FINANCIAL_FACTS=505; source_sheet and source_column_header preserved")
    if not args.apply:
        print("PREFLIGHT=PASS")
        print("NO_MIGRATION_APPLIED; rerun with --apply to create a separate candidate.")
        return 0

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    candidate = candidate_dir / f"recovery_candidate_{stamp}.db"
    copy_sqlite(working, candidate)
    print(f"CANDIDATE_DATABASE={candidate}")

    sys.path.insert(0, str(repo))
    from sqlalchemy import create_engine, event
    from src.migrations.runner import MigrationRunner

    engine = create_engine("sqlite:///" + candidate.as_posix())
    @event.listens_for(engine, "connect")
    def _enable_fk(dbapi_connection, _record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    try:
        final_version = MigrationRunner(engine).upgrade()
        if final_version != 13:
            raise RecoveryStop(f"Unexpected final migration version: {final_version}")
    finally:
        engine.dispose()

    verify_db(candidate, EXPECTED_FINAL_LEDGER)
    after_snapshot = table_snapshot(candidate)
    for table, (count, digest, columns) in before_snapshot.items():
        if table not in after_snapshot:
            raise RecoveryStop(f"Existing table disappeared: {table}")
        after_count, after_digest, after_columns = after_snapshot[table]
        if after_count != count or after_digest != digest:
            raise RecoveryStop(f"Existing table data changed: {table}")
        if not set(columns).issubset(after_columns):
            raise RecoveryStop(f"Existing table columns were removed: {table}")
    if not {"source_sheet", "source_column_header"}.issubset(
        set(after_snapshot["raw_financial_facts"][2])
    ):
        raise RecoveryStop("Raw source metadata columns were not retained.")

    protected_after = {
        main_db: sha256_file(main_db),
        backup: sha256_file(backup),
        working: sha256_file(working),
    }
    if protected_after != protected_before:
        raise RecoveryStop("A protected input database changed during recovery.")

    print("RECOVERY_RESULT=PASS")
    print("FINAL_MIGRATION_VERSION=13")
    print("ORIGINAL_TABLE_DATA=UNCHANGED")
    print("RAW_FINANCIAL_FACTS=505")
    print("RAW_SOURCE_METADATA=RETAINED")
    print("MAIN_DB_AND_ORIGINAL_BACKUP_AND_WORKING_COPY=UNCHANGED")
    print(f"CANDIDATE_SHA256={sha256_file(candidate)}")
    return 0


if __name__ == "__main__":
    configure_logging("recover_historical_v9_database")
    install_exception_hooks("recover_historical_v9_database")
    try:
        raise SystemExit(main())
    except RecoveryStop:
        print("RECOVERY_STOP=See logs/recover_historical_v9_database.log for sanitized diagnostics.", file=sys.stderr)
        raise SystemExit(2)
    except Exception:
        print("RECOVERY_STOP=Unexpected failure; see sanitized diagnostics in the operation log.", file=sys.stderr)
        raise SystemExit(2)
