#!/usr/bin/env python3
"""Read-only independent audit of the historical-v9 recovery candidate."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation
import sqlite3
import sys

EXPECTED_WORKING_SHA256 = "3c0c1480685f6874ae4a5c2d2ee625f51a370c0e89bffa5978607eb50ff86cfd"
EXPECTED_MAIN_SHA256 = "b404232e77d9c73ea5fcadcadf6919fbfaec5247d862b7ac7deb7a1605e1b5a8"
EXPECTED_BACKUP_SHA256 = EXPECTED_WORKING_SHA256
EXPECTED_CANDIDATE_SHA256 = "5419c5aaa7525fe4ac2040b56b277798a9f90c3bd09763e7bac5b4ca0bad6463"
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
    (10, "canonical_jalali_excel_writer_after_legacy_v9"),
    (11, "market_fx_approval_scope_schema_after_legacy_v9"),
    (12, "canonical_share_history_after_legacy_v9"),
    (13, "valid_jalali_and_derived_input_guards_after_legacy_v9"),
]
REQUIRED_TABLES = {
    "canonical_approvals", "canonical_identity_bindings", "canonical_reports",
    "canonical_company_fiscal_calendars", "canonical_ingestion_audits",
    "canonical_report_versions", "canonical_financial_periods",
    "canonical_dimension_sets", "canonical_dimension_members",
    "canonical_financial_facts", "canonical_fact_provenance",
    "canonical_share_observations", "company_software_lifecycle",
}
REQUIRED_INDEXES = {
    "uq_company_ticker", "uq_company_codal_symbol",
    "uq_market_daily_jalali_identity", "uq_fx_jalali_identity",
    "uq_derived_input_normalized_source_role",
    "uq_derived_input_derived_source_role",
    "uq_share_observation_root_identity",
}
REQUIRED_TRIGGERS = {
    "trg_company_use_start_immutable", "trg_company_use_start_no_delete",
    "trg_share_observations_no_update", "trg_share_observations_no_delete",
    "trg_share_observation_insert_guard", "trg_share_observation_supersedes_guard",
    "trg_market_jalali_valid_insert", "trg_market_jalali_valid_update",
    "trg_fx_jalali_valid_insert", "trg_fx_jalali_valid_update",
    "trg_canonical_period_start_jalali_valid_insert",
    "trg_canonical_period_start_jalali_valid_update",
    "trg_canonical_period_end_jalali_valid_insert",
    "trg_canonical_period_end_jalali_valid_update",
    "trg_share_effective_jalali_valid_insert",
    "trg_share_effective_jalali_valid_update",
    "trg_software_use_start_jalali_valid_insert",
    "trg_software_use_start_jalali_valid_update",
    "trg_canonical_period_date_order_insert",
    "trg_canonical_period_date_order_update",
    "trg_market_jalali_identity_insert_complete",
    "trg_market_jalali_identity_update_complete",
    "trg_fx_jalali_identity_insert_complete",
    "trg_fx_jalali_identity_update_complete",
}


class AuditFailure(RuntimeError):
    pass


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def connect_ro(path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA query_only=ON")
    return conn


def table_names(conn: sqlite3.Connection) -> set[str]:
    return {r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
    )}


def snapshot(conn: sqlite3.Connection) -> dict[str, tuple[int, str, tuple[str, ...]]]:
    result = {}
    for table in sorted(table_names(conn) - {"schema_migrations"}):
        qtable = '"' + table.replace('"', '""') + '"'
        cols = tuple(r[1] for r in conn.execute(f"PRAGMA table_info({qtable})"))
        if not cols:
            raise AuditFailure(f"Cannot inspect columns for table {table}")
        qcols = ", ".join('"' + c.replace('"', '""') + '"' for c in cols)
        rows = conn.execute(f"SELECT {qcols} FROM {qtable}").fetchall()
        normalized = sorted(repr(tuple(row)) for row in rows)
        digest = hashlib.sha256("\n".join(normalized).encode("utf-8")).hexdigest()
        result[table] = (len(rows), digest, cols)
    return result


def verify_integrity(path: Path) -> None:
    with connect_ro(path) as conn:
        integrity = [r[0] for r in conn.execute("PRAGMA integrity_check")]
        if integrity != ["ok"]:
            raise AuditFailure(f"SQLite integrity_check failed for {path}: {integrity}")
        violations = conn.execute("PRAGMA foreign_key_check").fetchall()
        if violations:
            raise AuditFailure(f"Foreign-key violations in {path}: {violations[:5]}")


@service_operation("cli.audit_historical_v9_recovery_candidate.main")
def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--candidate",
        type=Path,
        default=Path("D:/migration-staging/recovery_candidate_20261201_190744.db"),
    )
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[2]
    working = Path("D:/migration-staging/recovery_working.db")
    candidate = args.candidate.resolve()
    main_db = repo / "tehran_stock.db"
    backup = repo / "tehran_stock_before_migration9_cleanup_20261118_152253.db"

    for path in (working, candidate, main_db, backup):
        if not path.is_file():
            raise AuditFailure(f"Required database file is missing: {path}")
    if candidate in {working.resolve(), main_db.resolve(), backup.resolve()}:
        raise AuditFailure("Candidate path points to a protected database.")

    expected_hashes = {
        working: EXPECTED_WORKING_SHA256,
        main_db: EXPECTED_MAIN_SHA256,
        backup: EXPECTED_BACKUP_SHA256,
        candidate: EXPECTED_CANDIDATE_SHA256,
    }
    actual_hashes = {p: sha256(p) for p in expected_hashes}
    for path, expected in expected_hashes.items():
        if actual_hashes[path] != expected:
            raise AuditFailure(f"Fingerprint mismatch for {path}: {actual_hashes[path]}")

    for path in (working, candidate, main_db, backup):
        verify_integrity(path)

    with connect_ro(working) as src, connect_ro(candidate) as dst:
        source_ledger = [tuple(r) for r in src.execute(
            "SELECT version,name FROM schema_migrations ORDER BY version"
        )]
        candidate_ledger = [tuple(r) for r in dst.execute(
            "SELECT version,name FROM schema_migrations ORDER BY version"
        )]
        if candidate_ledger != EXPECTED_LEDGER:
            raise AuditFailure(f"Candidate migration ledger mismatch: {candidate_ledger!r}")
        if source_ledger != EXPECTED_LEDGER[:9]:
            raise AuditFailure(f"Working-copy ledger mismatch: {source_ledger!r}")

        source_snapshot = snapshot(src)
        candidate_snapshot = snapshot(dst)
        for table, (count, digest, columns) in source_snapshot.items():
            if table not in candidate_snapshot:
                raise AuditFailure(f"Original table missing from candidate: {table}")
            c_count, c_digest, c_columns = candidate_snapshot[table]
            if (count, digest) != (c_count, c_digest):
                raise AuditFailure(f"Original table data mismatch: {table}")
            if not set(columns).issubset(c_columns):
                raise AuditFailure(f"Original columns missing from candidate: {table}")

        raw = dst.execute(
            "SELECT COUNT(*), COUNT(source_sheet), COUNT(source_column_header) "
            "FROM raw_financial_facts"
        ).fetchone()
        if tuple(raw) != (505, 505, 505):
            raise AuditFailure(f"Raw financial fact/metadata count mismatch: {tuple(raw)}")

        tables = table_names(dst)
        missing_tables = REQUIRED_TABLES - tables
        if missing_tables:
            raise AuditFailure(f"Required canonical tables missing: {sorted(missing_tables)}")

        indexes = {r[0] for r in dst.execute(
            "SELECT name FROM sqlite_master WHERE type='index'"
        )}
        missing_indexes = REQUIRED_INDEXES - indexes
        if missing_indexes:
            raise AuditFailure(f"Required indexes missing: {sorted(missing_indexes)}")

        triggers = {r[0] for r in dst.execute(
            "SELECT name FROM sqlite_master WHERE type='trigger'"
        )}
        missing_triggers = REQUIRED_TRIGGERS - triggers
        if missing_triggers:
            raise AuditFailure(f"Required triggers missing: {sorted(missing_triggers)}")

        for table in ("fx_rates", "fx_conversion_rules"):
            ddl = dst.execute(
                "SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)
            ).fetchone()
            if ddl is None or "EXCHANGE_CENTER" not in ddl[0]:
                raise AuditFailure(f"{table} does not contain the EXCHANGE_CENTER rate type.")

        raw_columns = {r[1] for r in dst.execute("PRAGMA table_info(raw_financial_facts)")}
        if not {"source_sheet", "source_column_header"}.issubset(raw_columns):
            raise AuditFailure("Historical source metadata columns are missing.")

        print(f"CANDIDATE={candidate}")
        print(f"CANDIDATE_SHA256={actual_hashes[candidate]}")
        print("SQLITE_INTEGRITY=PASS (all four databases)")
        print("FOREIGN_KEY_CHECK=PASS (all four databases)")
        print("MIGRATION_LEDGER=PASS (historical v9 lineage through v13)")
        print(f"ORIGINAL_TABLES_COMPARED={len(source_snapshot)}")
        print("ORIGINAL_TABLE_DATA_AND_COLUMNS=PASS")
        print("RAW_FINANCIAL_FACTS=505; SOURCE_METADATA=505/505")
        print(f"CANONICAL_TABLES={len(REQUIRED_TABLES)}; INDEXES=PASS; TRIGGERS=PASS")
        print("FX_EXCHANGE_CENTER_CONSTRAINTS=PASS")
        print("AUDIT_RESULT=PASS")
    return 0


if __name__ == "__main__":
    configure_logging("audit_historical_v9_recovery_candidate")
    install_exception_hooks("audit_historical_v9_recovery_candidate")
    try:
        raise SystemExit(main())
    except (AuditFailure, sqlite3.Error, OSError):
        print("AUDIT_STOP=See sanitized operation log for diagnostics.", file=sys.stderr)
        raise SystemExit(2)
