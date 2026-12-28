r"""Safely promote the independently audited recovery candidate to the app DB.

Run from the repository root after closing the application:
    .\.venv\Scripts\python.exe src\scripts\restore_audited_recovery_candidate.py

The script is deliberately pinned to the exact audited candidate and known
pre-restore hashes. It creates a timestamped copy of the current damaged DB,
stages the candidate beside the target, verifies it, and atomically replaces
the target. It never modifies the historical backup or recovery working copy.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import os
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation


ROOT = Path(__file__).resolve().parents[2]
MAIN_DB = ROOT / "tehran_stock.db"
CANDIDATE = Path(r"D:\migration-staging\recovery_candidate_20261201_190744.db")
HISTORICAL_BACKUP = ROOT / "tehran_stock_before_migration9_cleanup_20261118_152253.db"
WORKING_COPY = Path(r"D:\migration-staging\recovery_working.db")

EXPECTED_MAIN_SHA256 = "b404232e77d9c73ea5fcadcadf6919fbfaec5247d862b7ac7deb7a1605e1b5a8"
EXPECTED_CANDIDATE_SHA256 = "5419c5aaa7525fe4ac2040b56b277798a9f90c3bd09763e7bac5b4ca0bad6463"
EXPECTED_HISTORICAL_SHA256 = "3c0c1480685f6874ae4a5c2d2ee625f51a370c0e89bffa5978607eb50ff86cfd"
EXPECTED_WORKING_SHA256 = EXPECTED_HISTORICAL_SHA256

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


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_database(path: Path, *, expected_hash: str | None = None) -> None:
    if not path.is_file():
        raise RuntimeError(f"Required database file is missing: {path}")
    actual_hash = sha256(path)
    if expected_hash and actual_hash != expected_hash:
        raise RuntimeError(
            f"SHA256 mismatch for {path}: expected={expected_hash}; actual={actual_hash}"
        )
    uri = path.resolve().as_uri() + "?mode=ro"
    connection = sqlite3.connect(uri, uri=True, timeout=2.0)
    try:
        connection.execute("PRAGMA query_only=ON")
        integrity = [row[0] for row in connection.execute("PRAGMA integrity_check")]
        if integrity != ["ok"]:
            raise RuntimeError(f"SQLite integrity check failed for {path}: {integrity}")
        fk = connection.execute("PRAGMA foreign_key_check").fetchall()
        if fk:
            raise RuntimeError(f"Foreign-key violations in {path}: {fk[:10]}")
    finally:
        connection.close()


def verify_candidate(path: Path) -> None:
    check_database(path, expected_hash=EXPECTED_CANDIDATE_SHA256)
    connection = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        ledger = connection.execute(
            "SELECT version, name FROM schema_migrations ORDER BY version"
        ).fetchall()
        if ledger != EXPECTED_LEDGER:
            raise RuntimeError(f"Candidate migration ledger mismatch: {ledger!r}")
        tables = {
            row[0] for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
        }
        required = {
            "raw_financial_facts",
            "canonical_approvals",
            "canonical_identity_bindings",
            "canonical_reports",
            "canonical_company_fiscal_calendars",
            "canonical_ingestion_audits",
            "canonical_report_versions",
            "canonical_financial_periods",
            "canonical_dimension_sets",
            "canonical_dimension_members",
            "canonical_financial_facts",
            "canonical_fact_provenance",
            "canonical_share_observations",
            "company_software_lifecycle",
        }
        missing = sorted(required - tables)
        if missing:
            raise RuntimeError(f"Candidate missing required tables: {missing}")
        raw_count, sheet_count, header_count = connection.execute(
            "SELECT COUNT(*), COUNT(source_sheet), COUNT(source_column_header) "
            "FROM raw_financial_facts"
        ).fetchone()
        if (raw_count, sheet_count, header_count) != (505, 505, 505):
            raise RuntimeError(
                "Candidate raw fact/source metadata counts are not 505/505/505: "
                f"{(raw_count, sheet_count, header_count)!r}"
            )
    finally:
        connection.close()


@service_operation("cli.restore_audited_recovery_candidate.main")
def main() -> int:
    print(f"REPOSITORY_ROOT={ROOT}")
    print(f"MAIN_DATABASE={MAIN_DB}")
    print(f"AUDITED_CANDIDATE={CANDIDATE}")

    # Require all protected sources to remain at the audited byte identities.
    check_database(MAIN_DB, expected_hash=EXPECTED_MAIN_SHA256)
    check_database(HISTORICAL_BACKUP, expected_hash=EXPECTED_HISTORICAL_SHA256)
    check_database(WORKING_COPY, expected_hash=EXPECTED_WORKING_SHA256)
    verify_candidate(CANDIDATE)

    # SQLite sidecars can indicate an open app or uncheckpointed state.
    for suffix in ("-wal", "-shm"):
        sidecar = Path(str(MAIN_DB) + suffix)
        if sidecar.exists() and sidecar.stat().st_size:
            raise RuntimeError(
                f"Non-empty SQLite sidecar exists: {sidecar}. "
                "Close the app and resolve the sidecar before restoring."
            )

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    damaged_backup = ROOT / f"tehran_stock_damaged_before_restore_{stamp}.db"
    if damaged_backup.exists():
        raise RuntimeError(f"Refusing to overwrite existing safety copy: {damaged_backup}")

    # Preserve the exact current target before staging any replacement.
    shutil.copy2(MAIN_DB, damaged_backup)
    if sha256(damaged_backup) != EXPECTED_MAIN_SHA256:
        raise RuntimeError("Safety copy hash does not match the pre-restore main DB.")

    fd, temp_name = tempfile.mkstemp(
        prefix="tehran_stock_restore_", suffix=".db.tmp", dir=str(ROOT)
    )
    os.close(fd)
    staged = Path(temp_name)
    try:
        shutil.copy2(CANDIDATE, staged)
        if sha256(staged) != EXPECTED_CANDIDATE_SHA256:
            raise RuntimeError("Staged replacement hash differs from audited candidate.")
        verify_candidate(staged)

        # Atomic same-volume replacement. If post-check fails, roll back from
        # the preserved pre-restore copy using another same-directory temp.
        os.replace(staged, MAIN_DB)
        try:
            verify_candidate(MAIN_DB)
            if sha256(MAIN_DB) != EXPECTED_CANDIDATE_SHA256:
                raise RuntimeError("Post-replacement main DB hash mismatch.")
        except Exception:
            rollback_fd, rollback_name = tempfile.mkstemp(
                prefix="tehran_stock_rollback_", suffix=".db.tmp", dir=str(ROOT)
            )
            os.close(rollback_fd)
            rollback_temp = Path(rollback_name)
            try:
                shutil.copy2(damaged_backup, rollback_temp)
                os.replace(rollback_temp, MAIN_DB)
            finally:
                if rollback_temp.exists():
                    rollback_temp.unlink()
            raise
    finally:
        if staged.exists():
            staged.unlink()

    # Recheck that historical sources were not touched during promotion.
    if sha256(HISTORICAL_BACKUP) != EXPECTED_HISTORICAL_SHA256:
        raise RuntimeError("Historical backup changed unexpectedly.")
    if sha256(WORKING_COPY) != EXPECTED_WORKING_SHA256:
        raise RuntimeError("Recovery working copy changed unexpectedly.")

    print(f"DAMAGED_MAIN_SAFETY_COPY={damaged_backup}")
    print(f"DAMAGED_MAIN_SAFETY_COPY_SHA256={sha256(damaged_backup)}")
    print(f"RESTORED_MAIN_SHA256={sha256(MAIN_DB)}")
    print("RESTORED_LEDGER=1..13 (historical v9 lineage)")
    print("RAW_FINANCIAL_FACTS=505; SOURCE_METADATA=505/505")
    print("HISTORICAL_BACKUP_AND_WORKING_COPY=UNCHANGED")
    print("RESTORE_RESULT=PASS")
    return 0


if __name__ == "__main__":
    configure_logging("restore_audited_recovery_candidate")
    install_exception_hooks("restore_audited_recovery_candidate")
    try:
        raise SystemExit(main())
    except Exception:
        print("RESTORE_RESULT=STOP")
        print("REASON=See logs/restore_audited_recovery_candidate.log for sanitized diagnostics.", file=sys.stderr)
        raise SystemExit(2)
