"""Collect Task 003 Company/Industry evidence from the configured SQLite DB.

Run from the same working directory used to launch the application:
    .\\.venv\\Scripts\\python.exe src/scripts/inspect_company_industry_state.py

The script opens an existing SQLite file in read-only/query-only mode. It prints
catalog definitions and aggregate counts only; it never prints company names,
tickers, national IDs, or row-level company data, and never writes an output file.
"""
from __future__ import annotations

import ast
import logging
import json
from pathlib import Path
import sqlite3
from typing import Any

from sqlalchemy.engine import make_url

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

_logger = logging.getLogger("analyzer.cli")


ROOT = Path(__file__).resolve().parents[2]
DATABASE_CONFIG = ROOT / "src" / "core" / "database.py"
SEED_CONFIG = ROOT / "src" / "scripts" / "seed_data.py"
LEGACY_COMPANY_FIELDS = ("national_id", "status", "is_active", "created_at")


def _read_configured_database_url() -> str:
    try:
        tree = ast.parse(DATABASE_CONFIG.read_text(encoding="utf-8-sig"))
    except (OSError, SyntaxError, UnicodeError) as exc:
        raise RuntimeError("DATABASE_CONFIG_READ_FAILED") from exc

    matches = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "DATABASE_URL"
            for target in node.targets
        ):
            matches.append(node.value)
        elif (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id == "DATABASE_URL"
        ):
            matches.append(node.value)
    if len(matches) != 1:
        raise RuntimeError("Expected exactly one static DATABASE_URL assignment.")
    try:
        value = ast.literal_eval(matches[0])
    except (ValueError, TypeError) as exc:
        raise RuntimeError("DATABASE_URL must be a literal string.") from exc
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
    if not url.database or url.database == ":memory:":
        raise RuntimeError("Configured SQLite URL does not name a database file.")
    path = Path(url.database).expanduser()
    if not path.is_absolute():
        path = cwd / path
    try:
        return path.resolve(strict=False)
    except OSError as exc:
        raise RuntimeError("DATABASE_PATH_RESOLUTION_FAILED") from exc


def _read_approved_catalog() -> list[dict[str, str]]:
    """Read the literal approved catalog from seed_data.py without importing it."""
    try:
        tree = ast.parse(SEED_CONFIG.read_text(encoding="utf-8-sig"))
    except (OSError, SyntaxError, UnicodeError) as exc:
        raise RuntimeError("SEED_CONFIG_READ_FAILED") from exc

    matches = [
        node.value for node in tree.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "LOCKED_V1_INDUSTRIES"
                for target in node.targets)
    ]
    if len(matches) != 1:
        raise RuntimeError("Expected exactly one LOCKED_V1_INDUSTRIES literal.")
    try:
        value = ast.literal_eval(matches[0])
    except (ValueError, TypeError) as exc:
        raise RuntimeError("LOCKED_V1_INDUSTRIES must be a literal list.") from exc
    if (not isinstance(value, list) or not all(
        isinstance(item, dict)
        and set(item) == {"industry_code", "industry_name"}
        and all(isinstance(item[key], str) and item[key].strip()
                for key in ("industry_code", "industry_name"))
        for item in value
    )):
        raise RuntimeError("LOCKED_V1_INDUSTRIES has an unexpected shape.")
    codes = [item["industry_code"] for item in value]
    if len(codes) != len(set(codes)):
        raise RuntimeError("LOCKED_V1_INDUSTRIES contains duplicate codes.")
    return sorted(value, key=lambda item: item["industry_code"])


def _quote_identifier(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def _table_names(connection: sqlite3.Connection) -> set[str]:
    return {
        row[0] for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' "
            "AND name NOT LIKE 'sqlite_%'"
        )
    }


def _columns(connection: sqlite3.Connection, table: str) -> set[str]:
    return {
        row["name"] for row in connection.execute(
            f"PRAGMA table_info({_quote_identifier(table)})"
        )
    }


def _duplicate_summary(connection: sqlite3.Connection, column: str) -> dict[str, int]:
    quoted = _quote_identifier(column)
    groups = connection.execute(
        f"SELECT COUNT(*) FROM ("
        f"SELECT {quoted} FROM companies "
        f"WHERE {quoted} IS NOT NULL AND TRIM(CAST({quoted} AS TEXT)) <> '' "
        f"GROUP BY {quoted} HAVING COUNT(*) > 1)"
    ).fetchone()[0]
    excess_rows = connection.execute(
        f"SELECT COALESCE(SUM(n - 1), 0) FROM ("
        f"SELECT COUNT(*) AS n FROM companies "
        f"WHERE {quoted} IS NOT NULL AND TRIM(CAST({quoted} AS TEXT)) <> '' "
        f"GROUP BY {quoted} HAVING COUNT(*) > 1)"
    ).fetchone()[0]
    return {"duplicate_value_groups": int(groups), "excess_rows": int(excess_rows)}


def _collect_company_industry_evidence(
    connection: sqlite3.Connection,
    approved_catalog: list[dict[str, str]],
) -> dict[str, Any]:
    tables = _table_names(connection)
    if "industries" not in tables or "companies" not in tables:
        raise RuntimeError("Required companies/industries table is absent.")

    industry_rows = connection.execute(
        "SELECT industry_code, industry_name, COUNT(*) AS row_count "
        "FROM industries GROUP BY industry_code, industry_name "
        "ORDER BY industry_code, industry_name"
    ).fetchall()
    observed = [
        {
            "industry_code": row["industry_code"],
            "industry_name": row["industry_name"],
            "row_count": int(row["row_count"]),
        }
        for row in industry_rows
    ]
    expected_by_code = {item["industry_code"]: item["industry_name"]
                        for item in approved_catalog}
    by_code: dict[str | None, int] = {}
    for row in observed:
        code = row["industry_code"]
        by_code[code] = by_code.get(code, 0) + row["row_count"]

    industry_columns = _columns(connection, "industries")
    company_columns = _columns(connection, "companies")
    company_counts: dict[str, Any] = {
        "row_count": int(connection.execute("SELECT COUNT(*) FROM companies").fetchone()[0]),
        "blank_or_null_ticker_rows": None,
        "ticker_duplicates": None,
        "codal_symbol_duplicates": None,
        "legacy_field_non_null_rows": {},
    }
    if "ticker" in company_columns:
        company_counts["blank_or_null_ticker_rows"] = int(connection.execute(
            "SELECT COUNT(*) FROM companies "
            "WHERE ticker IS NULL OR TRIM(CAST(ticker AS TEXT)) = ''"
        ).fetchone()[0])
        company_counts["ticker_duplicates"] = _duplicate_summary(connection, "ticker")
    if "codal_symbol" in company_columns:
        company_counts["codal_symbol_duplicates"] = _duplicate_summary(
            connection, "codal_symbol"
        )
    for field in LEGACY_COMPANY_FIELDS:
        if field in company_columns:
            company_counts["legacy_field_non_null_rows"][field] = int(
                connection.execute(
                    f"SELECT COUNT(*) FROM companies "
                    f"WHERE {_quote_identifier(field)} IS NOT NULL"
                ).fetchone()[0]
            )
        else:
            company_counts["legacy_field_non_null_rows"][field] = "COLUMN_ABSENT"

    parent_count: int | str = "COLUMN_ABSENT"
    if "parent_industry_id" in industry_columns:
        parent_count = int(connection.execute(
            "SELECT COUNT(*) FROM industries WHERE parent_industry_id IS NOT NULL"
        ).fetchone()[0])

    index_names = {
        row["name"]: row["sql"]
        for row in connection.execute(
            "SELECT name, sql FROM sqlite_master WHERE type='index' "
            "AND name IN ('uq_company_ticker','uq_company_codal_symbol')"
        )
    }
    index_info = {}
    for name in ("uq_company_ticker", "uq_company_codal_symbol"):
        index_info[name] = {
            "exists": name in index_names,
            "sql": index_names.get(name),
        }

    catalog_comparison = []
    for item in approved_catalog:
        catalog_comparison.append({
            **item,
            "observed_row_count": by_code.get(item["industry_code"], 0),
            "observed_name_matches_approved": (
                len([row for row in observed
                     if row["industry_code"] == item["industry_code"]]) == 1
                and all(row["industry_name"] == item["industry_name"]
                        for row in observed
                        if row["industry_code"] == item["industry_code"])
            ),
        })
    unexpected_codes = sorted(
        (code for code in by_code if code not in expected_by_code),
        key=lambda code: "" if code is None else code,
    )
    return {
        "industry_catalog": {
            "approved_v1": catalog_comparison,
            "observed_code_name_counts": observed,
            "unexpected_codes": [
                {"industry_code": code, "row_count": by_code[code]}
                for code in unexpected_codes
            ],
        },
        "company": company_counts,
        "industry_hierarchy": {
            "parent_industry_id_non_null_rows": parent_count,
        },
        "expected_company_indexes": index_info,
        "deployment_scope": (
            "NOT DETERMINED BY DATABASE SNAPSHOT; confirm whether seed_data.py "
            "is used only for development/bootstrap or also in deployed environments."
        ),
        "privacy": (
            "Aggregate counts and approved Industry catalog names only; "
            "no company-level names, tickers, national IDs, or row data emitted."
        ),
    }


@service_operation("cli.inspect_company_industry_state.run")
def _run() -> int:
    try:
        url_text = _read_configured_database_url()
        database_path = _configured_database_path(url_text, Path.cwd().resolve())
        approved_catalog = _read_approved_catalog()
    except RuntimeError as exc:
        _logger.error("cli_operation_failed operation=cli.inspect_company_industry_state.resolve_config error_type=%s", type(exc).__name__)
        print("STOP: configuration could not be resolved safely; consult the application log.")
        return 2

    if not database_path.is_file():
        print(f"STOP: configured database file does not exist: {database_path}")
        return 2

    try:
        connection = sqlite3.connect(
            database_path.as_uri() + "?mode=ro", uri=True, timeout=1.0
        )
        connection.row_factory = sqlite3.Row
        try:
            connection.execute("PRAGMA query_only=ON")
            if connection.execute("PRAGMA query_only").fetchone()[0] != 1:
                raise RuntimeError("SQLite query_only mode could not be enabled.")
            evidence = _collect_company_industry_evidence(
                connection, approved_catalog
            )
            print(json.dumps({
                "database_path": str(database_path),
                "sqlite_version": connection.execute(
                    "SELECT sqlite_version()"
                ).fetchone()[0],
                "query_only": True,
                "evidence": evidence,
            }, ensure_ascii=False, indent=2))
            return 0
        finally:
            connection.close()
    except (OSError, sqlite3.Error, RuntimeError) as exc:
        _logger.error("cli_operation_failed operation=cli.inspect_company_industry_state.collect_evidence error_type=%s", type(exc).__name__)
        print("STOP: read-only evidence collection failed safely; consult the application log.")
        return 2


if __name__ == "__main__":
    configure_logging("cli")
    install_exception_hooks("cli")
    raise SystemExit(_run())
