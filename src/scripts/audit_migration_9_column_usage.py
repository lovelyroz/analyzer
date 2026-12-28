from __future__ import annotations

import logging
import sqlite3
from pathlib import Path

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

_logger = logging.getLogger("analyzer.cli")


@service_operation("cli.audit_migration_9_column_usage.run")
def main() -> None:
    ROOT = Path(__file__).resolve().parents[2]
    DB = ROOT / "tehran_stock.db"
    OUTPUT = ROOT / "reply.md"

    if not DB.exists():
        raise FileNotFoundError(f"Database not found: {DB}")

    report = [
        "# Migration 9 Column Usage Audit",
        f"Database: {DB}",
        "",
    ]

    connection = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)

    try:
        columns = {
            row[1]
            for row in connection.execute(
                "PRAGMA table_info(raw_financial_facts)"
            )
        }

        targets = ["source_sheet", "source_column_header"]

        for column in targets:
            report.append(f"## {column}")

            if column not in columns:
                report.append("COLUMN NOT FOUND")
                report.append("")
                continue

            total, non_null, distinct_count = connection.execute(
                f"""
                SELECT
                    COUNT(*),
                    COUNT({column}),
                    COUNT(DISTINCT {column})
                FROM raw_financial_facts
                """
            ).fetchone()

            report.extend([
                f"Total rows: {total}",
                f"Non-null rows: {non_null}",
                f"Distinct non-null values: {distinct_count}",
                "Sample values:"
            ])

            samples = connection.execute(
                f"""
                SELECT DISTINCT {column}
                FROM raw_financial_facts
                WHERE {column} IS NOT NULL
                LIMIT 20
                """
            ).fetchall()

            report.extend(f"- {row[0]!r}" for row in samples)
            report.append("")

    finally:
        connection.close()

    report.append("## Source Code References")

    for folder in ["src"]:
        for path in (ROOT / folder).rglob("*.py"):
            if "__pycache__" in path.parts:
                continue

            content = path.read_text(
                encoding="utf-8",
                errors="replace"
            )

            for line_number, line in enumerate(content.splitlines(), 1):
                if any(
                    name in line
                    for name in ["source_sheet", "source_column_header"]
                ):
                    report.append(
                        f"{path.relative_to(ROOT)}:{line_number}: {line.strip()}"
                    )

    OUTPUT.write_text("\n".join(report), encoding="utf-8")

    print(f"Report written: {OUTPUT}")
    print(f"Report size: {OUTPUT.stat().st_size} bytes")

    if not DB.exists():
        _logger.error("cli_operation_failed operation=cli.audit_migration_9_column_usage.run error_code=DATABASE_NOT_FOUND")
        raise RuntimeError("AUDIT_DATABASE_NOT_FOUND")


if __name__ == "__main__":
    configure_logging("cli")
    install_exception_hooks("cli")
    main()
