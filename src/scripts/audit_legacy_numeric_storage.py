"""Read-only inventory of declared numeric SQLite columns on the Analyzer DB.

No financial values are printed and no database writes are performed.
"""
from __future__ import annotations

import argparse
import logging
import sqlite3
from pathlib import Path

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

_logger = logging.getLogger("analyzer.cli")


def quote_identifier(value: str) -> str:
    return '"' + value.replace('"', '""') + '"'


def is_declared_numeric(declared_type: str) -> bool:
    kind = (declared_type or "").upper()
    return any(token in kind for token in ("NUMERIC", "DECIMAL", "REAL", "FLOAT", "DOUBLE"))


@service_operation("cli.audit_legacy_numeric_storage.inspect_database")
def inspect_database(database: Path) -> int:
    resolved = database.resolve()
    if not resolved.is_file():
        raise RuntimeError("AUDIT_DATABASE_NOT_FOUND")

    connection = sqlite3.connect(resolved.as_uri() + "?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    try:
        connection.execute("PRAGMA query_only=ON")
        integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
        foreign_keys = connection.execute("PRAGMA foreign_key_check").fetchall()
        print(f"DATABASE={resolved}")
        print(f"SQLITE_INTEGRITY={integrity}")
        print(f"FOREIGN_KEY_VIOLATIONS={len(foreign_keys)}")
        if integrity != "ok" or foreign_keys:
            print("AUDIT_RESULT=FAIL")
            return 2

        tables = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' "
            "AND name NOT LIKE 'sqlite_%' ORDER BY name"
        ).fetchall()
        numeric_columns = 0
        numeric_rows = 0
        for table_row in tables:
            table = table_row["name"]
            table_sql = quote_identifier(table)
            columns = connection.execute(f"PRAGMA table_info({table_sql})").fetchall()
            for column in columns:
                declared = column["type"] or ""
                if not is_declared_numeric(declared):
                    continue
                name = column["name"]
                col_sql = quote_identifier(name)
                counts = connection.execute(
                    f"SELECT typeof({col_sql}) AS storage_class, COUNT(*) AS n "
                    f"FROM {table_sql} GROUP BY typeof({col_sql}) "
                    "ORDER BY storage_class"
                ).fetchall()
                storage_map = {item["storage_class"]: item["n"] for item in counts}
                rows = sum(storage_map.values())
                numeric_rows += rows
                null_count = connection.execute(
                    f"SELECT COUNT(*) FROM {table_sql} WHERE {col_sql} IS NULL"
                ).fetchone()[0]
                fractional = connection.execute(
                    f"SELECT COUNT(*) FROM {table_sql} WHERE {col_sql} IS NOT NULL "
                    f"AND typeof({col_sql}) IN ('integer','real') "
                    f"AND CAST({col_sql} AS REAL) != CAST({col_sql} AS INTEGER)"
                ).fetchone()[0]
                real_fractional = connection.execute(
                    f"SELECT COUNT(*) FROM {table_sql} WHERE typeof({col_sql})='real' "
                    f"AND CAST({col_sql} AS REAL) != CAST({col_sql} AS INTEGER)"
                ).fetchone()[0]
                numeric_columns += 1
                storage = ",".join(f"{key}:{value}" for key, value in storage_map.items()) or "empty"
                print(
                    f"NUMERIC_COLUMN table={table} column={name} declared={declared} "
                    f"rows={rows} storage=[{storage}] nulls={null_count} "
                    f"fractional_rows={fractional} real_fractional_rows={real_fractional}"
                )

        print(f"TABLES_INSPECTED={len(tables)}")
        print(f"DECLARED_NUMERIC_COLUMNS_INSPECTED={numeric_columns}")
        print(f"ROWS_IN_DECLARED_NUMERIC_COLUMNS={numeric_rows}")
        print("NOTE=Financial values are not printed; fractional counts are diagnostic only.")
        print("AUDIT_RESULT=PASS")
        return 0
    finally:
        connection.close()


@service_operation("cli.audit_legacy_numeric_storage.inspect_fractional_raw_facts")
def inspect_fractional_raw_facts(connection: sqlite3.Connection) -> int:
    columns = {
        row["name"] for row in connection.execute("PRAGMA table_info(raw_financial_facts)")
    }
    wanted = [
        "raw_fact_id", "value", "source_sheet", "source_column_header",
        "source_row", "report_version_id", "period_id",
    ]
    selected = [name for name in wanted if name in columns]
    if "raw_fact_id" not in selected or "value" not in selected:
        print("FRACTIONAL_RECORD_DETAIL=UNAVAILABLE_REQUIRED_COLUMNS_MISSING")
        return 0
    projection = ", ".join(quote_identifier(name) for name in selected)
    rows = connection.execute(
        f"SELECT {projection} FROM raw_financial_facts "
        "WHERE typeof(value)='real' AND value != CAST(value AS INTEGER) "
        "ORDER BY raw_fact_id"
    ).fetchall()
    print(f"FRACTIONAL_RAW_FACT_RECORDS={len(rows)}")
    for row in rows:
        parts = [f"{name}={row[name]}" for name in selected]
        print("FRACTIONAL_RAW_FACT " + " | ".join(parts))
    return len(rows)


@service_operation("cli.audit_legacy_numeric_storage.main")
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--database",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "tehran_stock.db",
        help="SQLite database path (default: repository tehran_stock.db)",
    )
    parser.add_argument(
        "--show-fractional-records",
        action="store_true",
        help="Print exact fractional raw facts and their Excel source coordinates (read-only).",
    )
    args = parser.parse_args()

    # Keep the normal storage-class audit behavior; the optional detail report
    # uses a second read-only connection and never changes the database.
    result = inspect_database(args.database)
    if result:
        _logger.error("cli_operation_failed operation=cli.audit_legacy_numeric_storage.main error_code=AUDIT_FAILED status=%s", result)
        return result
    if not args.show_fractional_records:
        return result
    connection = sqlite3.connect(args.database.resolve().as_uri() + "?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    try:
        connection.execute("PRAGMA query_only=ON")
        inspect_fractional_raw_facts(connection)
    finally:
        connection.close()
    return 0


if __name__ == "__main__":
    configure_logging("cli")
    install_exception_hooks("cli")
    raise SystemExit(main())
