#!/usr/bin/env python3
"""Owner-run, fail-closed rehearsal of current migrations 9-12 on a SQLite copy.

This utility never calls MigrationRunner.upgrade() and never opens the source or
backup database through SQLAlchemy. It creates a fresh staging copy via SQLite's
backup API, then applies exactly one migration at a time to that copy.

Run from the repository root with the project's virtual-environment Python. A new staging file is created for every run; existing rehearsal databases are never reused.
"""
from __future__ import annotations

import argparse
import base64
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import sys
from datetime import datetime, timezone
from typing import Any

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

from sqlalchemy import create_engine, event, inspect, text
from sqlalchemy.engine import Engine

# Historical owner-verified fingerprints. A mismatch means this script's
# preconditions are stale; do not override these values without a new review.
EXPECTED_SOURCE_SHA256 = "0587f13ebfc5634cf0a4fcdbec9eb49117783e3081cf1ed8f331d6e0e8689818"
EXPECTED_BACKUP_SHA256 = "3c0c1480685f6874ae4a5c2d2ee625f51a370c0e89bffa5978607eb50ff86cfd"
EXPECTED_LEDGER = [
    (1, "baseline_schema"),
    (2, "mapping_and_derived_schema"),
    (3, "normalized_fact_multi_source_provenance"),
    (4, "one_current_report_version"),
    (5, "market_daily_jalali_components"),
    (6, "fx_rates_jalali_components"),
    (7, "forecast_version_repository"),
    (8, "remove_forecast_output_persistence"),
]
MIGRATION_NAMES = {
    9: "canonical_jalali_excel_writer",
    10: "market_fx_approval_scope_schema",
    11: "canonical_share_history",
    12: "valid_jalali_and_derived_input_guards",
}
EXPECTED_NEW_TABLES = {
    9: {
        "canonical_approvals", "canonical_identity_bindings", "canonical_reports",
        "canonical_report_versions", "canonical_company_fiscal_calendars",
        "canonical_ingestion_audits", "canonical_financial_periods",
        "canonical_dimension_sets", "canonical_dimension_members",
        "canonical_financial_facts", "canonical_fact_provenance",
    },
    10: set(),
    11: {"canonical_share_observations", "company_software_lifecycle"},
    12: set(),
}
EXPECTED_NEW_INDEXES = {
    9: {"uq_company_ticker", "uq_company_codal_symbol"},
    10: {"uq_market_daily_jalali_identity", "uq_fx_jalali_identity"},
    11: {"uq_share_observation_root_identity"},
    12: {"uq_derived_input_normalized_source_role", "uq_derived_input_derived_source_role"},
}
EXPECTED_NEW_TRIGGERS = {
    "trg_market_jalali_identity_insert_complete",
    "trg_market_jalali_identity_update_complete",
    "trg_fx_jalali_identity_insert_complete",
    "trg_fx_jalali_identity_update_complete",
    "trg_company_use_start_immutable",
    "trg_company_use_start_no_delete",
    "trg_share_observations_no_update",
    "trg_share_observations_no_delete",
    "trg_share_observation_insert_guard",
    "trg_share_observation_supersedes_guard",
}


class StopRehearsal(RuntimeError):
    pass


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


@contextmanager
def sqlite_ro(path: Path):
    uri = path.resolve().as_uri() + "?mode=ro"
    conn = sqlite3.connect(uri, uri=True)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA query_only=ON")
    try:
        yield conn
    finally:
        conn.close()


def ledger(conn: sqlite3.Connection) -> list[tuple[int, str]]:
    exists = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='schema_migrations'"
    ).fetchone()
    if not exists:
        raise StopRehearsal("schema_migrations table is missing")
    return [(int(r[0]), str(r[1])) for r in conn.execute(
        "SELECT version, name FROM schema_migrations ORDER BY version"
    )]


def verify_integrity(conn: sqlite3.Connection, label: str) -> None:
    result = [r[0] for r in conn.execute("PRAGMA integrity_check")]
    if result != ["ok"]:
        raise StopRehearsal(f"{label}: PRAGMA integrity_check failed: {result!r}")
    fk = [tuple(r) for r in conn.execute("PRAGMA foreign_key_check")]
    if fk:
        raise StopRehearsal(f"{label}: foreign_key_check returned violations: {fk[:10]!r}")


def schema_objects(conn: sqlite3.Connection) -> list[tuple[str, str, str, str | None]]:
    return [tuple(r) for r in conn.execute(
        "SELECT type, name, tbl_name, sql FROM sqlite_master "
        "WHERE name NOT LIKE 'sqlite_%' ORDER BY type, name"
    )]


def schema_fingerprint(conn: sqlite3.Connection) -> str:
    payload = json.dumps(schema_objects(conn), ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def encode_value(value: Any) -> Any:
    if isinstance(value, bytes):
        return {"__bytes__": base64.b64encode(value).decode("ascii")}
    if value is None or isinstance(value, (str, int, float)):
        return value
    return {"__type__": type(value).__name__, "value": str(value)}


def table_snapshot(conn: sqlite3.Connection, exclude_ledger: bool = True) -> dict[str, dict[str, Any]]:
    names = [r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
    )]
    result: dict[str, dict[str, Any]] = {}
    for table in names:
        if exclude_ledger and table == "schema_migrations":
            continue
        cols = [r[1] for r in conn.execute(f'PRAGMA table_info("{table.replace(chr(34), chr(34)*2)}")')]
        quoted = ", ".join('"' + c.replace('"', '""') + '"' for c in cols)
        rows = conn.execute(f'SELECT {quoted} FROM "{table.replace(chr(34), chr(34)*2)}"').fetchall() if cols else []
        normalized = [json.dumps([encode_value(v) for v in tuple(row)], ensure_ascii=False,
                                  sort_keys=True, separators=(",", ":")) for row in rows]
        normalized.sort()
        digest = hashlib.sha256("\n".join(normalized).encode("utf-8")).hexdigest()
        result[table] = {"columns": cols, "count": len(rows), "sha256": digest}
    return result


def snapshot_fingerprint(snapshot: dict[str, dict[str, Any]]) -> str:
    payload = json.dumps(snapshot, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def compare_retained_data(before: dict[str, dict[str, Any]], after_conn: sqlite3.Connection, label: str) -> None:
    """Ensure every pre-existing table retains all old columns, rows and values."""
    after_tables = {r[0] for r in after_conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
    )}
    for table, prior in before.items():
        if table not in after_tables:
            raise StopRehearsal(f"{label}: pre-existing table disappeared: {table}")
        escaped = table.replace('"', '""')
        after_cols = [r[1] for r in after_conn.execute(f'PRAGMA table_info("{escaped}")')]
        missing = [c for c in prior["columns"] if c not in after_cols]
        if missing:
            raise StopRehearsal(f"{label}: columns removed from {table}: {missing}")
        selected = prior["columns"]
        quoted = ", ".join('"' + c.replace('"', '""') + '"' for c in selected)
        rows = after_conn.execute(f'SELECT {quoted} FROM "{escaped}"').fetchall()
        normalized = [json.dumps([encode_value(v) for v in tuple(row)], ensure_ascii=False,
                                  sort_keys=True, separators=(",", ":")) for row in rows]
        normalized.sort()
        digest = hashlib.sha256("\n".join(normalized).encode("utf-8")).hexdigest()
        if len(rows) != prior["count"] or digest != prior["sha256"]:
            raise StopRehearsal(
                f"{label}: retained data mismatch in {table}; "
                f"count {prior['count']}->{len(rows)}, checksum {prior['sha256']}->{digest}"
            )


def verify_source_and_backup(source: Path, backup: Path) -> tuple[str, str]:
    if not source.is_file() or not backup.is_file():
        raise StopRehearsal("Source database or verified backup does not exist")
    source_hash = sha256_file(source)
    backup_hash = sha256_file(backup)
    if source_hash != EXPECTED_SOURCE_SHA256:
        raise StopRehearsal(
            f"Source SHA-256 differs from owner-verified baseline: {source_hash}"
        )
    if backup_hash != EXPECTED_BACKUP_SHA256:
        raise StopRehearsal(
            f"Backup SHA-256 differs from owner-verified baseline: {backup_hash}"
        )
    with sqlite_ro(source) as conn:
        verify_integrity(conn, "source database")
        if ledger(conn) != EXPECTED_LEDGER:
            raise StopRehearsal(f"Source migration ledger is not the exact expected v1-v8 ledger: {ledger(conn)!r}")
    with sqlite_ro(backup) as conn:
        verify_integrity(conn, "verified backup")
    return source_hash, backup_hash


def make_staging_copy(source: Path, staging_file: Path) -> None:
    # Reserve a new filename before SQLite opens it; never overwrite an existing file.
    fd = os.open(staging_file, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        with sqlite_ro(source) as src:
            dst = sqlite3.connect(staging_file)
            try:
                src.backup(dst)
                dst.commit()
            finally:
                dst.close()
    except Exception:
        # Preserve even a failed copy for inspection; never silently delete it.
        raise


def make_engine(path: Path) -> Engine:
    # Absolute URL only; no dependency on process CWD or DATABASE_URL.
    url = "sqlite:///" + path.resolve().as_posix()
    engine = create_engine(url, connect_args={"check_same_thread": False})

    @event.listens_for(engine, "connect")
    def _enable_fk(dbapi_connection, _record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    return engine


def validate_migration_delta(before_objects, after_objects, version: int) -> None:
    """Fail closed on every schema addition/removal outside exact migration allowlists."""
    before = {(o[0], o[1]): o for o in before_objects}
    after = {(o[0], o[1]): o for o in after_objects}
    removed = sorted(set(before) - set(after))
    if removed:
        raise StopRehearsal(f"Migration {version}: schema objects were removed: {removed}")
    changed = sorted(k for k in set(before) & set(after) if before[k][3] != after[k][3])
    allowed_changed_tables = {
        ("table", "fx_rates"), ("table", "fx_conversion_rules"),
        ("table", "canonical_approvals"), ("table", "canonical_fact_provenance"),
    }
    if version != 10 and changed:
        raise StopRehearsal(f"Migration {version}: unexpected existing DDL changes: {changed}")
    if version == 10 and any(k not in allowed_changed_tables for k in changed):
        raise StopRehearsal(f"Migration 10: unexpected existing DDL changes: {changed}")

    added = set(after) - set(before)
    actual_tables = {name for kind, name in added if kind == "table"}
    actual_indexes = {name for kind, name in added if kind == "index"}
    actual_triggers = {name for kind, name in added if kind == "trigger"}
    expected_tables = EXPECTED_NEW_TABLES[version]
    expected_indexes = EXPECTED_NEW_INDEXES[version]
    expected_triggers = ({
        9: set(),
        10: {
            "trg_market_jalali_identity_insert_complete",
            "trg_market_jalali_identity_update_complete",
            "trg_fx_jalali_identity_insert_complete",
            "trg_fx_jalali_identity_update_complete",
        },
        11: {
            "trg_company_use_start_immutable", "trg_company_use_start_no_delete",
            "trg_share_observations_no_update", "trg_share_observations_no_delete",
            "trg_share_observation_insert_guard", "trg_share_observation_supersedes_guard",
        },
        12: {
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
        },
    }[version])
    # SQLite's internal sqlite_autoindex_* objects are intentionally omitted by schema_objects().
    if actual_tables != expected_tables:
        raise StopRehearsal(
            f"Migration {version}: table delta mismatch; expected={sorted(expected_tables)}, actual={sorted(actual_tables)}"
        )
    if actual_indexes != expected_indexes:
        raise StopRehearsal(
            f"Migration {version}: index delta mismatch; expected={sorted(expected_indexes)}, actual={sorted(actual_indexes)}"
        )
    if actual_triggers != expected_triggers:
        raise StopRehearsal(
            f"Migration {version}: trigger delta mismatch; expected={sorted(expected_triggers)}, actual={sorted(actual_triggers)}"
        )


def _run_rehearsal(args: argparse.Namespace) -> int:
    repo = Path(__file__).resolve().parents[2]
    source = args.source_db.resolve()
    backup = args.backup_db.resolve()
    staging_parent = args.staging_dir.resolve()

    if not staging_parent.is_dir():
        raise StopRehearsal(f"Staging parent directory must already exist: {staging_parent}")
    if source != (repo / "tehran_stock.db").resolve():
        raise StopRehearsal(f"Source must be the verified repository target path: {repo / 'tehran_stock.db'}")
    if backup != (repo / "tehran_stock_before_migration9_cleanup_20261118_152253.db").resolve():
        raise StopRehearsal("Backup path is not the owner-verified historical backup")
    if staging_parent == repo or repo in staging_parent.parents:
        raise StopRehearsal("Staging directory must be outside the repository")
    if staging_parent == source.parent or source.parent in staging_parent.parents:
        raise StopRehearsal("Staging directory must not be inside the source database directory")
    if staging_parent == backup.parent or backup.parent in staging_parent.parents:
        raise StopRehearsal("Staging directory must not be inside the backup directory")

    source_hash_before, backup_hash_before = verify_source_and_backup(source, backup)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    staging_file = staging_parent / f"analyzer_migration_rehearsal_{stamp}.db"
    make_staging_copy(source, staging_file)

    with sqlite_ro(staging_file) as conn:
        verify_integrity(conn, "fresh staging copy")
        if ledger(conn) != EXPECTED_LEDGER:
            raise StopRehearsal("Fresh staging copy ledger differs from source v1-v8")
        with sqlite_ro(source) as source_conn:
            if schema_fingerprint(conn) != schema_fingerprint(source_conn):
                raise StopRehearsal("Fresh staging schema fingerprint differs from source")
            source_snapshot = table_snapshot(source_conn)
            staging_snapshot = table_snapshot(conn)
            if snapshot_fingerprint(staging_snapshot) != snapshot_fingerprint(source_snapshot):
                raise StopRehearsal("Fresh staging row counts/checksums differ from source")

    print(f"STAGING_DATABASE={staging_file}")
    print(f"SOURCE_SHA256_BEFORE={source_hash_before}")
    print(f"BACKUP_SHA256_BEFORE={backup_hash_before}")
    print(f"SQLITE_VERSION={sqlite3.sqlite_version}")

    # Import after establishing repo root; no app DATABASE_URL is read.
    sys.path.insert(0, str(repo))
    from src.migrations.runner import _migration_list  # noqa: PLC0415

    migrations = {m.version: m for m in _migration_list()}
    engine = make_engine(staging_file)
    try:
        for version in (9, 10, 11, 12):
            with sqlite_ro(staging_file) as ro:
                current_ledger = ledger(ro)
                expected_before = EXPECTED_LEDGER + [
                    (v, MIGRATION_NAMES[v]) for v in (9, 10, 11) if v < version
                ]
                if current_ledger != expected_before:
                    raise StopRehearsal(f"Before migration {version}, unexpected ledger: {current_ledger!r}")
                before_data = table_snapshot(ro)
                before_objects = schema_objects(ro)
                before_schema_hash = schema_fingerprint(ro)

            migration = migrations.get(version)
            if migration is None or migration.name != MIGRATION_NAMES[version]:
                raise StopRehearsal(f"Migration {version} definition/name does not match the reviewed source")
            print(f"MIGRATION_{version}_START={migration.name}")
            migration.apply(engine)

            with sqlite_ro(staging_file) as ro:
                verify_integrity(ro, f"after migration {version}")
                compare_retained_data(before_data, ro, f"after migration {version}")
                after_objects = schema_objects(ro)
                validate_migration_delta(before_objects, after_objects, version)
                after_schema_hash = schema_fingerprint(ro)
                # Migration-specific required structures.
                tables = {r[0] for r in ro.execute("SELECT name FROM sqlite_master WHERE type='table'")}
                if version == 9:
                    required = {"canonical_approvals", "canonical_identity_bindings", "canonical_reports",
                                "canonical_report_versions", "canonical_company_fiscal_calendars",
                                "canonical_ingestion_audits", "canonical_financial_periods",
                                "canonical_dimension_sets", "canonical_dimension_members",
                                "canonical_financial_facts", "canonical_fact_provenance"}
                    if not required.issubset(tables):
                        raise StopRehearsal("Migration 9 did not create all required canonical tables")
                    indexes = {r[0] for r in ro.execute("SELECT name FROM sqlite_master WHERE type='index'")}
                    required_indexes = {"uq_company_ticker", "uq_company_codal_symbol"}
                    if not required_indexes.issubset(indexes):
                        raise StopRehearsal("Migration 9 company uniqueness indexes are incomplete")
                elif version == 10:
                    for table in ("canonical_approvals", "canonical_fact_provenance"):
                        cols = {r[1] for r in ro.execute(f'PRAGMA table_info("{table}")')}
                        needed = "scope_json" if table == "canonical_approvals" else "source_token"
                        if needed not in cols:
                            raise StopRehearsal(f"Migration 10 did not add {needed} to {table}")
                    indexes = {r[0] for r in ro.execute("SELECT name FROM sqlite_master WHERE type='index'")}
                    required_indexes = {"uq_market_daily_jalali_identity", "uq_fx_jalali_identity"}
                    if not required_indexes.issubset(indexes):
                        raise StopRehearsal("Migration 10 Jalali unique indexes are incomplete")
                    triggers = {r[0] for r in ro.execute("SELECT name FROM sqlite_master WHERE type='trigger'")}
                    required_triggers = {
                        "trg_market_jalali_identity_insert_complete",
                        "trg_market_jalali_identity_update_complete",
                        "trg_fx_jalali_identity_insert_complete",
                        "trg_fx_jalali_identity_update_complete",
                    }
                    if not required_triggers.issubset(triggers):
                        raise StopRehearsal("Migration 10 Jalali completeness trigger set is incomplete")
                elif version == 11:
                    required = {"canonical_share_observations", "company_software_lifecycle"}
                    if not required.issubset(tables):
                        raise StopRehearsal("Migration 11 did not create both share-history tables")
                    triggers = {r[0] for r in ro.execute("SELECT name FROM sqlite_master WHERE type='trigger'")}
                    required_triggers = {"trg_company_use_start_immutable", "trg_company_use_start_no_delete",
                                         "trg_share_observations_no_update", "trg_share_observations_no_delete",
                                         "trg_share_observation_insert_guard", "trg_share_observation_supersedes_guard"}
                    if not required_triggers.issubset(triggers):
                        raise StopRehearsal("Migration 11 append-only/lifecycle trigger set is incomplete")
                elif version == 12:
                    indexes = {r[0] for r in ro.execute("SELECT name FROM sqlite_master WHERE type='index'")}
                    required_indexes = {
                        "uq_derived_input_normalized_source_role",
                        "uq_derived_input_derived_source_role",
                    }
                    if not required_indexes.issubset(indexes):
                        raise StopRehearsal("Migration 12 derived-input partial unique indexes are incomplete")
                    index_sql = {r[0]: r[1] for r in ro.execute(
                        "SELECT name, sql FROM sqlite_master WHERE type='index' AND name IN "
                        "('uq_derived_input_normalized_source_role', 'uq_derived_input_derived_source_role')"
                    )}
                    if "normalized_fact_id IS NOT NULL" not in (index_sql.get("uq_derived_input_normalized_source_role") or ""):
                        raise StopRehearsal("Migration 12 normalized-input index predicate is missing")
                    if "derived_input_fact_id IS NOT NULL" not in (index_sql.get("uq_derived_input_derived_source_role") or ""):
                        raise StopRehearsal("Migration 12 derived-input index predicate is missing")
                    triggers = {r[0] for r in ro.execute("SELECT name FROM sqlite_master WHERE type='trigger'")}
                    required_triggers = {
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
                    }
                    if not required_triggers.issubset(triggers):
                        raise StopRehearsal("Migration 12 Jalali validation/period-order trigger set is incomplete")

            # Ledger insertion occurs only after apply + all structural/data checks pass.
            with engine.begin() as connection:
                connection.execute(text(
                    "INSERT INTO schema_migrations(version, name, applied_at) "
                    "VALUES (:version, :name, :applied_at)"
                ), {"version": version, "name": migration.name,
                    "applied_at": datetime.now(timezone.utc).replace(tzinfo=None)})
            with sqlite_ro(staging_file) as ro:
                verify_integrity(ro, f"ledger verification after migration {version}")
                expected = EXPECTED_LEDGER + [
                    (v, MIGRATION_NAMES[v]) for v in (9, 10, 11) if v < version
                ] + [(version, migration.name)]
                if ledger(ro) != expected:
                    raise StopRehearsal(f"Ledger verification failed after migration {version}")
                # Recheck every pre-existing table's old columns and values after ledger write.
                compare_retained_data(before_data, ro, f"after ledger write for migration {version}")
                final_schema_hash = schema_fingerprint(ro)
            print(f"MIGRATION_{version}_PASS=1")
            print(f"MIGRATION_{version}_SCHEMA_SHA256_BEFORE={before_schema_hash}")
            print(f"MIGRATION_{version}_SCHEMA_SHA256_AFTER={final_schema_hash}")
            print(f"MIGRATION_{version}_RETAINED_DATA_SHA256={snapshot_fingerprint(before_data)}")

        with sqlite_ro(staging_file) as ro:
            expected_final_ledger = EXPECTED_LEDGER + [(v, MIGRATION_NAMES[v]) for v in (9, 10, 11, 12)]
            if ledger(ro) != expected_final_ledger:
                raise StopRehearsal("Final ledger is not exactly versions 1-12")
            verify_integrity(ro, "final staging database")
            print("FINAL_LEDGER=" + repr(ledger(ro)))
            print("FINAL_SCHEMA_SHA256=" + schema_fingerprint(ro))
            print("FINAL_TABLE_COUNTS=" + json.dumps({k: v["count"] for k, v in table_snapshot(ro).items()}, sort_keys=True))

        source_hash_after = sha256_file(source)
        backup_hash_after = sha256_file(backup)
        if source_hash_after != source_hash_before or source_hash_after != EXPECTED_SOURCE_SHA256:
            raise StopRehearsal("Source database hash changed during rehearsal")
        if backup_hash_after != backup_hash_before or backup_hash_after != EXPECTED_BACKUP_SHA256:
            raise StopRehearsal("Verified backup hash changed during rehearsal")
        print(f"SOURCE_SHA256_AFTER={source_hash_after}")
        print(f"BACKUP_SHA256_AFTER={backup_hash_after}")
        print("ORIGINAL_AND_BACKUP_UNCHANGED=1")
        print("REHEARSAL_RESULT=PASS")
        return 0
    finally:
        engine.dispose()


@service_operation("cli.run_staging_migrations_9_12.run")
def run(args: argparse.Namespace) -> int:
    """Run rehearsal and verify source/backup immutability even on failure."""
    repo = Path(__file__).resolve().parents[2]
    source = args.source_db.resolve()
    backup = args.backup_db.resolve()
    expected_source = (repo / "tehran_stock.db").resolve()
    expected_backup = (repo / "tehran_stock_before_migration9_cleanup_20261118_152253.db").resolve()
    if source != expected_source or backup != expected_backup:
        raise StopRehearsal("Source/backup paths do not match the fixed, reviewed repository paths")
    initial_source_hash = sha256_file(source) if source.is_file() else None
    initial_backup_hash = sha256_file(backup) if backup.is_file() else None
    try:
        return _run_rehearsal(args)
    finally:
        final_source_hash = sha256_file(source) if source.is_file() else None
        final_backup_hash = sha256_file(backup) if backup.is_file() else None
        unchanged = (
            initial_source_hash is not None and initial_source_hash == final_source_hash
            and initial_backup_hash is not None and initial_backup_hash == final_backup_hash
        )
        print(f"FINAL_SOURCE_SHA256={final_source_hash}")
        print(f"FINAL_BACKUP_SHA256={final_backup_hash}")
        print(f"ORIGINAL_AND_BACKUP_UNCHANGED={1 if unchanged else 0}")
        if not unchanged:
            print("CRITICAL: source or verified backup changed during rehearsal", file=sys.stderr)
            raise StopRehearsal("Source/backup immutability check failed in finalization")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-db", type=Path, default=Path("tehran_stock.db"))
    parser.add_argument("--backup-db", type=Path,
                        default=Path("tehran_stock_before_migration9_cleanup_20261118_152253.db"))
    parser.add_argument("--staging-dir", type=Path, required=True,
                        help="Existing directory outside the repository and source/backup directory")
    args = parser.parse_args()
    try:
        return run(args)
    except Exception:
        print("REHEARSAL_RESULT=FAIL: see sanitized operation log for diagnostics.", file=sys.stderr)
        # Independent post-failure guard: confirm the two protected files were
        # not modified even when a migration or a verification step raises.
        for label, path, expected in (
            ("SOURCE", args.source_db.resolve(), EXPECTED_SOURCE_SHA256),
            ("BACKUP", args.backup_db.resolve(), EXPECTED_BACKUP_SHA256),
        ):
            try:
                actual = sha256_file(path)
                print(f"{label}_SHA256_AFTER_FAILURE={actual}", file=sys.stderr)
                if actual != expected:
                    print(f"CRITICAL: {label} hash differs from owner-verified baseline", file=sys.stderr)
            except Exception:
                print(f"CRITICAL: could not verify {label} after failure; inspect sanitized operation log.", file=sys.stderr)
        print("STOP: staging database and logs are preserved; do not retry or repair automatically.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    configure_logging("run_staging_migrations_9_12")
    install_exception_hooks("run_staging_migrations_9_12")
    try:
        raise SystemExit(main())
    except Exception:
        print("Staging rehearsal stopped. See sanitized operation log.", file=sys.stderr)
        raise SystemExit(2)
