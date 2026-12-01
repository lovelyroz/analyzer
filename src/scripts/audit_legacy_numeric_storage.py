"""Read-only inventory of numeric SQLite storage on the restored Analyzer database.

This script does not open a writable connection, modify schema/data, or print
financial values. It reports declared numeric columns and SQLite storage-class
counts so the legacy NUMERIC/float boundary can be reviewed before any design
or migration decision.
"""
from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path


NUMERIC_TYPE_MARKERS = ("INT", "REAL", "FLOA", "DOUB", "NUM", "DEC")


def quote_identifier(value: str) -> str:
    return '"' + value.replace('"', '""') + '"'


def inspect_database(database: Path) -> int:
    resolved = database.resolve()
    if not resolved.is_file():
        raise SystemExit(f"DATABASE_NOT_FOUND={resolved}")

    uri = resolved.as_uri() + "?mode=ro"
    connection = sqlite3.connect(uri, uri=True)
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
        total_columns = 0
        total_rows = 0
        for table_row in tables:
            table = table_row["name"]
            table_sql = quote_identifier(table)
            columns = connection.execute(
                f"PRAGMA table_info({table_sql})"
            ).fetchall()
            row_count = connection.execute(
                f"SELECT COUNT(*) FROM {table_sql}"
            ).fetchone()[0]
            total_rows += row_count
            for column in columns:
                declared = (column["type"] or "").upper()
                if not any(marker in declared for marker in NUMERIC_TYPE_MARKERS):
                    continue
                name = column["name"]
                col_sql = quote_identifier(name)
                counts = connection.execute(
                    f"SELECT typeof({col_sql}) AS storage_class, COUNT(*) AS n "
                    f"FROM {table_sql} GROUP BY typeof({col_sql}) "
                    "ORDER BY storage_class"
                ).fetchall()
                storage = ",".join(
                    f"{item['storage_class']}:{item['n']}" for item in counts
                ) or "empty"
                non_integer_numeric = connection.execute(
                    f"SELECT COUNT(*) FROM {table_sql} "
                    f"WHERE {col_sql} IS NOT NULL "
                    f"AND typeof({col_sql}) IN ('integer','real') "
                    f"AND CAST({col_sql} AS REAL) != CAST({col_sql} AS INTEGER)"
                ).fetchone()[0]
                null_count = connection.execute(
                    f"SELECT COUNT(*) FROM {table_sql} WHERE {col_sql} IS NULL"
                ).fetchone()[0]
                total_columns += 1
                print(
                    f"NUMERIC_COLUMN table={table} column={name} "
                    f"declared={declared or '(empty)'} rows={row_count} "
                    f"storage=[{storage}] nulls={null_count} "
                    f"fractional_numeric_rows={non_integer_numeric}"
                )

        print(f"TABLES_INSPECTED={len(tables)}")
        print(f"NUMERIC_COLUMNS_INSPECTED={total_columns}")
        print(f"TOTAL_TABLE_ROWS_SUM={total_rows}")
        print("NOTE=No financial values were printed; fractional counts are diagnostic only.")
        print("AUDIT_RESULT=PASS")
        return 0
    finally:
        connection.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--database",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "tehran_stock.db",
        help="SQLite database path (default: repository tehran_stock.db)",
    )
    args = parser.parse_args()
    return inspect_database(args.database)


if __name__ == "__main__":
    raise SystemExit(main())
