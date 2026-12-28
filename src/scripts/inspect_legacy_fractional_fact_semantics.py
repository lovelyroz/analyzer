"""Read-only semantic inspection of the eight legacy fractional raw facts.

This script prints source item/header metadata and any mapping decisions.
It never writes to the database.
"""
from __future__ import annotations

import argparse
import logging
import sqlite3
from pathlib import Path

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

_logger = logging.getLogger("analyzer.cli")

TARGET_IDS = (246, 264, 270, 288, 450, 454, 459, 466)


def qi(value: str) -> str:
    return '"' + value.replace('"', '""') + '"'


def columns(connection: sqlite3.Connection, table: str) -> set[str]:
    return {row["name"] for row in connection.execute(f"PRAGMA table_info({qi(table)})")}


@service_operation("cli.inspect_legacy_fractional_fact_semantics.run")
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--database",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "tehran_stock.db",
    )
    args = parser.parse_args()
    database = args.database.resolve()
    if not database.is_file():
        raise SystemExit(f"DATABASE_NOT_FOUND={database}")

    connection = sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    try:
        connection.execute("PRAGMA query_only=ON")
        integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
        fk = connection.execute("PRAGMA foreign_key_check").fetchall()
        print(f"DATABASE={database}")
        print(f"SQLITE_INTEGRITY={integrity}")
        print(f"FOREIGN_KEY_VIOLATIONS={len(fk)}")
        if integrity != "ok" or fk:
            print("INSPECTION_RESULT=FAIL")
            return 2

        raw_columns = columns(connection, "raw_financial_facts")
        wanted_raw = (
            "raw_fact_id", "raw_item_name", "raw_item_code", "value", "unit",
            "currency", "source_section", "source_row", "source_column",
            "source_sheet", "source_column_header", "report_version_id", "period_id",
        )
        selected_raw = [name for name in wanted_raw if name in raw_columns]
        raw_sql = (
            f"SELECT {', '.join('r.' + qi(name) for name in selected_raw)} "
            f"FROM raw_financial_facts r WHERE r.raw_fact_id IN ({','.join('?' for _ in TARGET_IDS)}) "
            "ORDER BY r.raw_fact_id"
        )
        raw_rows = connection.execute(raw_sql, TARGET_IDS).fetchall()
        print(f"TARGET_RECORDS_FOUND={len(raw_rows)}")
        for row in raw_rows:
            print("RAW_FACT " + " | ".join(f"{key}={row[key]}" for key in selected_raw))

        mapping_columns = columns(connection, "mapping_decisions")
        if mapping_columns:
            metric_columns = columns(connection, "financial_metrics")
            joins = []
            select_parts = ["md.raw_fact_id"]
            for name in ("mapping_decision_id", "mapping_method", "review_status",
                         "composition_role", "confidence", "note", "transformation_spec"):
                if name in mapping_columns:
                    select_parts.append(f"md.{qi(name)}")
            if "metric_id" in mapping_columns and "metric_id" in metric_columns:
                joins.append("LEFT JOIN financial_metrics fm ON fm.metric_id = md.metric_id")
                for name in ("metric_id", "metric_code", "metric_name", "category",
                             "value_type", "flow_or_stock", "unit"):
                    if name in metric_columns:
                        select_parts.append(f"fm.{qi(name)} AS metric_{name}")
            mapping_sql = (
                "SELECT " + ", ".join(select_parts) +
                " FROM mapping_decisions md " + " ".join(joins) +
                f" WHERE md.raw_fact_id IN ({','.join('?' for _ in TARGET_IDS)}) "
                "ORDER BY md.raw_fact_id, md.mapping_decision_id"
            )
            mapping_rows = connection.execute(mapping_sql, TARGET_IDS).fetchall()
            print(f"MAPPING_DECISIONS_FOUND={len(mapping_rows)}")
            for row in mapping_rows:
                print("MAPPING " + " | ".join(f"{key}={row[key]}" for key in row.keys()))
        else:
            print("MAPPING_DECISIONS_TABLE=ABSENT")

        context_sql = """
            SELECT r.raw_fact_id, c.company_id, c.ticker, c.company_name,
                   i.industry_code, i.industry_name,
                   rp.report_id, rp.report_type, rp.title,
                   rv.version_number, rv.publication_datetime,
                   fp.period_type, fp.start_date, fp.end_date, fp.fiscal_year
            FROM raw_financial_facts r
            LEFT JOIN companies c ON c.company_id = r.company_id
            LEFT JOIN industries i ON i.industry_id = c.industry_id
            LEFT JOIN report_versions rv ON rv.report_version_id = r.report_version_id
            LEFT JOIN reports rp ON rp.report_id = rv.report_id
            LEFT JOIN financial_periods fp ON fp.period_id = r.period_id
            WHERE r.raw_fact_id IN (?,?,?,?,?,?,?,?)
            ORDER BY r.raw_fact_id
        """
        context_rows = connection.execute(context_sql, TARGET_IDS).fetchall()
        print(f"REPORT_CONTEXT_RECORDS={len(context_rows)}")
        for row in context_rows:
            print("REPORT_CONTEXT " + " | ".join(f"{key}={row[key]}" for key in row.keys()))

        print("INSPECTION_RESULT=PASS")
        return 0
    finally:
        connection.close()


if __name__ == "__main__":
    configure_logging("cli")
    install_exception_hooks("cli")
    raise SystemExit(main())
