"""Run the built-in synthetic SQLite schema inventory demo.

No input paths are accepted. A private disposable fixture is created and
removed by this command; this is not a project database audit utility.
"""
from __future__ import annotations

import argparse
import logging
import json
from pathlib import Path
import sqlite3
import tempfile

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

from src.preflight.sqlite_schema_inventory import (
    inventory_connection,
    serialize_report,
)


@service_operation("cli.inventory_synthetic_sqlite_schema.main")
def main(argv: list[str] | None = None) -> int:
    argparse.ArgumentParser(description=__doc__).parse_args(argv)
    with tempfile.TemporaryDirectory(prefix="analyzer-synthetic-sqlite-") as directory:
        fixture = Path(directory) / "synthetic_fixture.db"
        writer = sqlite3.connect(fixture)
        try:
            writer.execute("PRAGMA foreign_keys=ON")
            writer.executescript(
                """
                CREATE TABLE parent (
                    parent_id INTEGER PRIMARY KEY,
                    label TEXT NOT NULL
                );
                CREATE TABLE child (
                    child_id INTEGER PRIMARY KEY,
                    parent_id INTEGER NOT NULL,
                    amount INTEGER CHECK(amount >= 0),
                    FOREIGN KEY(parent_id) REFERENCES parent(parent_id)
                );
                CREATE INDEX ix_child_parent_amount
                    ON child(parent_id, amount) WHERE amount IS NOT NULL;
                CREATE VIEW child_view AS
                    SELECT child_id, parent_id FROM child;
                CREATE TRIGGER child_no_negative
                    BEFORE INSERT ON child
                    WHEN NEW.amount < 0
                    BEGIN SELECT RAISE(ABORT, 'negative amount'); END;
                """
            )
            writer.commit()
        finally:
            writer.close()

        uri = fixture.resolve().as_uri() + "?mode=ro"
        reader = sqlite3.connect(uri, uri=True)
        try:
            report = inventory_connection(reader)
        finally:
            reader.close()

    print(serialize_report(report))
    print("SYNTHETIC_FIXTURE_ONLY=1")
    return 0 if report["status"] in {
        "INVENTORY_COMPLETE_FOR_FIXTURE", "INDETERMINATE"
    } else 2


if __name__ == "__main__":
    configure_logging("cli")
    install_exception_hooks("cli")
    raise SystemExit(main())
