"""Print a safe, read-only inventory of the configured SQLite database.

Run from the same working directory used to launch the application:
    .\\.venv\\Scripts\\python.exe src/scripts/inspect_database_migration_state.py

This script reads DATABASE_URL as a static string assignment from
src/core/database.py; it does not import the application or migration runner.
It never creates a database, backup, temporary artifact, or output file.
"""
from __future__ import annotations

import ast
import logging
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
import sys
from typing import Any

from sqlalchemy.engine import make_url

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

_logger = logging.getLogger("analyzer.cli")


ROOT = Path(__file__).resolve().parents[2]
DATABASE_CONFIG = ROOT / "src" / "core" / "database.py"
CLEAN_LINEAGE_MIGRATION_NAMES = {
    1: "baseline_schema",
    2: "mapping_and_derived_schema",
    3: "normalized_fact_multi_source_provenance",
    4: "one_current_report_version",
    5: "market_daily_jalali_components",
    6: "fx_rates_jalali_components",
    7: "forecast_version_repository",
    8: "remove_forecast_output_persistence",
    9: "canonical_jalali_excel_writer",
    10: "market_fx_approval_scope_schema",
    11: "canonical_share_history",
    12: "valid_jalali_and_derived_input_guards",
    13: "company_report_template_catalog",
    14: "template_catalog_guard_hardening",
    15: "template_catalog_mutation_hardening",
    16: "canonical_value_conversion_policy",
    17: "shared_bank_template_scope",
    18: "forecast_output_persistence_removed_final",
    19: "nullable_check_integrity_guards",
    20: "migration_2_foreign_key_retrofit",
    21: "industry_catalog_seed_history",
    22: "manual_share_observation_audit",
    23: "versioned_feed_profile_catalog",
    24: "market_csv_source_columns",
    25: "market_daily_correction_workflow",
    26: "application_user_authentication",
    27: "historical_share_effective_dates_before_onboarding",
    28: "ingestion_actor_attribution",
}
HISTORICAL_V9_LINEAGE_MIGRATION_NAMES = {
    # Historical source archaeology verified that this lineage used the same
    # exact v1-v8 version/name pairs as the clean path before its distinct v9.
    1: "baseline_schema",
    2: "mapping_and_derived_schema",
    3: "normalized_fact_multi_source_provenance",
    4: "one_current_report_version",
    5: "market_daily_jalali_components",
    6: "fx_rates_jalali_components",
    7: "forecast_version_repository",
    8: "remove_forecast_output_persistence",
    9: "codal_excel_source_metadata",
    10: "canonical_jalali_excel_writer_after_legacy_v9",
    11: "market_fx_approval_scope_schema_after_legacy_v9",
    12: "canonical_share_history_after_legacy_v9",
    13: "valid_jalali_and_derived_input_guards_after_legacy_v9",
    14: "company_report_template_catalog_after_legacy_v9",
    15: "template_catalog_guard_hardening_after_legacy_v9",
    16: "template_catalog_mutation_hardening_after_legacy_v9",
    17: "canonical_value_conversion_policy_after_legacy_v9",
    18: "shared_bank_template_scope_after_legacy_v9",
    19: "forecast_output_persistence_removed_final_after_legacy_v9",
    20: "nullable_check_integrity_guards_after_legacy_v9",
    21: "migration_2_foreign_key_retrofit_after_legacy_v9",
    22: "industry_catalog_seed_history_after_legacy_v9",
    23: "manual_share_observation_audit_after_legacy_v9",
    24: "versioned_feed_profile_catalog_after_legacy_v9",
    25: "market_csv_source_columns_after_legacy_v9",
    26: "market_daily_correction_workflow_after_legacy_v9",
    27: "application_user_authentication_after_legacy_v9",
    28: "historical_share_effective_dates_before_onboarding_after_legacy_v9",
    29: "ingestion_actor_attribution_after_legacy_v9",
}


def _classify_migration_lineage(
    ledger: list[tuple[Any, ...]],
) -> tuple[str, dict[int, str]]:
    """Return the expected post-v8 names for a recognized v9 lineage."""
    v9_names = [name for version, name, *_rest in ledger if version == 9]
    if v9_names == ["canonical_jalali_excel_writer"]:
        return "CLEAN", CLEAN_LINEAGE_MIGRATION_NAMES
    if v9_names == ["codal_excel_source_metadata"]:
        return "HISTORICAL_V9", HISTORICAL_V9_LINEAGE_MIGRATION_NAMES
    return "UNKNOWN", {}
CANONICAL_TABLES = (
    "canonical_approvals",
    "canonical_identity_bindings",
    "canonical_company_fiscal_calendars",
    "canonical_ingestion_audits",
    "canonical_reports",
    "canonical_report_versions",
    "canonical_financial_periods",
    "canonical_dimension_sets",
    "canonical_dimension_members",
    "canonical_financial_facts",
    "canonical_fact_provenance",
    "financial_facts",  # proposed DB-DES-009 name, if present
    "canonical_share_observations",
    "company_software_lifecycle",
    "share_count_history",
    "corporate_actions",
)


def _read_configured_database_url() -> str:
    try:
        tree = ast.parse(DATABASE_CONFIG.read_text(encoding="utf-8-sig"))
    except (OSError, SyntaxError, UnicodeError) as exc:
        raise RuntimeError("DATABASE_CONFIG_READ_FAILED") from exc

    matches: list[ast.expr] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "DATABASE_URL"
            for target in node.targets
        ):
            matches.append(node.value)
        elif (isinstance(node, ast.AnnAssign)
              and isinstance(node.target, ast.Name)
              and node.target.id == "DATABASE_URL"):
            matches.append(node.value)
    if len(matches) != 1:
        raise RuntimeError("Expected exactly one static DATABASE_URL assignment.")
    try:
        value = ast.literal_eval(matches[0])
    except (ValueError, TypeError) as exc:
        raise RuntimeError("DATABASE_URL must be a literal string for safe inspection.") from exc
    if not isinstance(value, str):
        raise RuntimeError("DATABASE_URL is not a string.")
    return value


def _configured_database_path(url_text: str, cwd: Path) -> Path:
    try:
        url = make_url(url_text)
    except Exception as exc:
        raise RuntimeError("DATABASE_URL_MALFORMED") from exc
    if url.get_backend_name() != "sqlite":
        raise RuntimeError("Configured DATABASE_URL is not a SQLite URL.")
    database = url.database
    if not database or database == ":memory:":
        raise RuntimeError("Configured SQLite URL does not name an existing database file.")
    path = Path(database).expanduser()
    if not path.is_absolute():
        path = cwd / path
    try:
        return path.resolve(strict=False)
    except OSError as exc:
        raise RuntimeError("DATABASE_PATH_RESOLUTION_FAILED") from exc


def _quote_identifier(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def _print_jsonish(label: str, value: Any) -> None:
    print(f"{label}: {value!r}")


def _table_names(connection: sqlite3.Connection) -> list[str]:
    return [row[0] for row in connection.execute(
        "SELECT name FROM sqlite_master WHERE type='table' "
        "AND name NOT LIKE 'sqlite_%' ORDER BY name"
    )]


def _print_schema_and_counts(connection: sqlite3.Connection,
                             tables: list[str]) -> None:
    print("\n=== FULL SQLITE DDL (user tables/indexes/triggers/views) ===")
    ddl_rows = connection.execute(
        "SELECT type, name, tbl_name, sql FROM sqlite_master "
        "WHERE type IN ('table','index','trigger','view') "
        "AND name NOT LIKE 'sqlite_%' "
        "ORDER BY CASE type WHEN 'table' THEN 1 WHEN 'index' THEN 2 "
        "WHEN 'trigger' THEN 3 ELSE 4 END, name"
    ).fetchall()
    for row in ddl_rows:
        print(f"[{row['type']}] {row['name']} (table={row['tbl_name']})")
        print(row["sql"] if row["sql"] is not None else "<implicit index; no SQL>")

    print("\n=== TABLE STRUCTURE AND ROW COUNTS ===")
    counts: dict[str, int] = {}
    for table in tables:
        quoted = _quote_identifier(table)
        try:
            counts[table] = int(connection.execute(
                f"SELECT COUNT(*) FROM {quoted}"
            ).fetchone()[0])
            print(f"\n[TABLE {table}] row_count={counts[table]}")
            for pragma in ("table_info", "foreign_key_list", "index_list"):
                rows = connection.execute(
                    f"PRAGMA {pragma}({quoted})"
                ).fetchall()
                _print_jsonish(f"PRAGMA {pragma}", [dict(row) for row in rows])
        except sqlite3.Error as exc:
            raise RuntimeError("DATABASE_TABLE_INVENTORY_FAILED") from exc


def _print_ledger(connection: sqlite3.Connection,
                  tables: list[str]) -> list[tuple[Any, ...]]:
    print("\n=== SCHEMA MIGRATION LEDGER ===")
    if "schema_migrations" not in tables:
        print("schema_migrations: ABSENT")
        return []
    rows = connection.execute(
        "SELECT version, name, applied_at FROM schema_migrations ORDER BY version"
    ).fetchall()
    ledger = [(row["version"], row["name"], row["applied_at"]) for row in rows]
    _print_jsonish("entries", ledger)

    versions = [row[0] for row in ledger if isinstance(row[0], int)]
    counts = Counter(versions)
    duplicates = sorted(version for version, count in counts.items() if count > 1)
    gaps: list[int] = []
    if versions:
        gaps = sorted(set(range(1, max(versions) + 1)) - set(versions))
    name_counts = Counter(row[1] for row in ledger if row[1] is not None)
    duplicate_names = sorted(name for name, count in name_counts.items() if count > 1)
    lineage, expected_names = _classify_migration_lineage(ledger)
    anomalies: dict[str, Any] = {
        "non_positive_versions": [v for v in versions if v < 1],
        "invalid_version_rows": [row for row in ledger
                                  if not isinstance(row[0], int)],
        "missing_version_names": [row for row in ledger if not row[1]],
        "duplicate_versions": duplicates,
        "gaps_from_1_to_max": gaps,
        "duplicate_names": duplicate_names,
        "lineage_classification": lineage,
        "unexpected_version_names": [],
    }
    if lineage == "UNKNOWN":
        anomalies["lineage_note"] = (
            "Version 9 is absent, duplicated, or unrecognized; post-v8 "
            "migration names were not compared against either known lineage."
        )
    else:
        for version, name, _applied in ledger:
            expected_name = expected_names.get(version)
            if expected_name != name:
                anomalies["unexpected_version_names"].append({
                    "version": version,
                    "expected_for_classified_lineage": expected_name,
                    "observed": name,
                })
    _print_jsonish("anomalies", anomalies)
    return ledger


def _print_focused_diagnostics(connection: sqlite3.Connection,
                               tables: list[str],
                               ledger: list[tuple[Any, ...]]) -> None:
    table_set = set(tables)
    print("\n=== FOCUSED MIGRATION 9 / COMPATIBILITY DIAGNOSTICS ===")
    v9 = [(version, name, applied_at) for version, name, applied_at in ledger
          if version == 9]
    _print_jsonish("migration_9_ledger_entry", v9)

    raw_columns: set[str] = set()
    if "raw_financial_facts" in table_set:
        raw_columns = {row["name"] for row in connection.execute(
            'PRAGMA table_info("raw_financial_facts")'
        )}
    for column in ("source_sheet", "source_column_header"):
        if "raw_financial_facts" not in table_set or column not in raw_columns:
            print(f"raw_financial_facts.{column}: ABSENT")
            continue
        quoted_column = _quote_identifier(column)
        row = connection.execute(
            f"SELECT COUNT(*), COUNT({quoted_column}) FROM raw_financial_facts"
        ).fetchone()
        print(f"raw_financial_facts.{column}: present; rows={row[0]}; non_null={row[1]}")

    if "reports" in table_set:
        report_columns = {row["name"] for row in connection.execute(
            'PRAGMA table_info("reports")'
        )}
        if "report_type" in report_columns:
            rows = connection.execute(
                "SELECT report_type, COUNT(*) AS row_count FROM reports "
                "GROUP BY report_type ORDER BY report_type"
            ).fetchall()
            _print_jsonish("reports.report_type_counts", [dict(row) for row in rows])
        else:
            print("reports.report_type: ABSENT")
    else:
        print("reports table: ABSENT")

    for table in ("forecast_versions", "forecast_input_refs"):
        print(f"{table}: row_count={_count_if_present(connection, table, table_set)}")

    print("canonical_and_share_history_tables:")
    for table in CANONICAL_TABLES:
        if table in table_set:
            print(f"  {table}: present; row_count={_count_if_present(connection, table, table_set)}")
        else:
            print(f"  {table}: absent")

    relevant_objects = connection.execute(
        "SELECT type, name, tbl_name, sql FROM sqlite_master "
        "WHERE type IN ('index','trigger') AND name NOT LIKE 'sqlite_%' "
        "ORDER BY type, name"
    ).fetchall()
    tokens = ("market_daily_jalali", "market_jalali", "fx_jalali",
              "share_observation", "company_use_start")
    matches = [dict(row) for row in relevant_objects
               if any(token in (row["name"] or "").lower() for token in tokens)]
    _print_jsonish("migration_10_11_named_indexes_and_triggers", matches)


def _count_if_present(connection: sqlite3.Connection, table: str,
                      table_set: set[str]) -> int | str:
    if table not in table_set:
        return "ABSENT"
    return int(connection.execute(
        f"SELECT COUNT(*) FROM {_quote_identifier(table)}"
    ).fetchone()[0])


def _run_inventory() -> int:
    cwd = Path.cwd().resolve()
    print(f"working_directory: {cwd}")
    try:
        url_text = _read_configured_database_url()
        database_path = _configured_database_path(url_text, cwd)
    except RuntimeError as exc:
        print("STOP: configured database could not be resolved safely.")
        return 2
    print("configured_sqlite_url: [REDACTED]")
    print(f"resolved_database_path: {database_path}")
    if not database_path.is_file():
        print(f"STOP: expected database file does not already exist: {database_path}")
        return 2

    try:
        stat = database_path.stat()
        print("file_metadata:", {
            "size_bytes": stat.st_size,
            "modified_utc": datetime.fromtimestamp(
                stat.st_mtime, tz=timezone.utc
            ).isoformat(),
            "is_file": database_path.is_file(),
        })
        read_only_uri = database_path.as_uri() + "?mode=ro"
        connection = sqlite3.connect(
            read_only_uri, uri=True, timeout=1.0,
        )
        connection.row_factory = sqlite3.Row
        try:
            connection.execute("PRAGMA query_only=ON")
            print("query_only:", connection.execute("PRAGMA query_only").fetchone()[0])
            print("sqlite_version:", connection.execute(
                "SELECT sqlite_version()"
            ).fetchone()[0])
            _print_jsonish("PRAGMA database_list", [dict(row) for row in
                             connection.execute("PRAGMA database_list").fetchall()])
            print("journal_mode:", connection.execute(
                "PRAGMA journal_mode"
            ).fetchone()[0])

            tables = _table_names(connection)
            ledger = _print_ledger(connection, tables)
            _print_schema_and_counts(connection, tables)
            _print_focused_diagnostics(connection, tables, ledger)

            print("\n=== FOREIGN KEY CHECK ===")
            fk_violations = [tuple(row) for row in
                             connection.execute("PRAGMA foreign_key_check").fetchall()]
            _print_jsonish("violations", fk_violations)
            print("\n=== INTEGRITY CHECK ===")
            integrity = [row[0] for row in
                         connection.execute("PRAGMA integrity_check").fetchall()]
            _print_jsonish("result", integrity)
            return 0
        finally:
            connection.close()
    except (OSError, sqlite3.Error, RuntimeError) as exc:
        print("STOP: read-only inventory failed safely; consult the application log.")
        return 2


@service_operation("cli.inspect_database_migration_state.run_inventory")
def _run_logged_inventory() -> int:
    status = _run_inventory()
    if status != 0:
        raise RuntimeError("CLI_OPERATION_FAILED")
    return status


if __name__ == "__main__":
    configure_logging("cli")
    install_exception_hooks("cli")
    try:
        raise SystemExit(_run_logged_inventory())
    except Exception:
        _logger.error("cli_operation_failed operation=cli.inspect_database_migration_state.run_inventory")
        print("STOP: inventory failed safely; consult the application log.")
        raise SystemExit(2)
