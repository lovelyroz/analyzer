
import sqlite3
from pathlib import Path

FILES = [
    Path("tehran_stock.db"),
    Path("tehran_stock_before_migration9_cleanup_20261118_152253.db"),
]

TABLES_TO_COUNT = [
    "schema_migrations",
    "companies",
    "financial_periods",
    "reports",
    "report_versions",
    "raw_financial_facts",
]

for path in FILES:
    print("\n" + "=" * 70)
    print("DATABASE:", path.name)
    print("=" * 70)

    if not path.exists():
        print("FILE NOT FOUND")
        continue

    uri = path.resolve().as_uri() + "?mode=ro"
    conn = sqlite3.connect(uri, uri=True)

    try:
        conn.execute("PRAGMA query_only=ON")

        print("INTEGRITY:", conn.execute(
            "PRAGMA integrity_check"
        ).fetchone()[0])

        print("PAGE_COUNT:", conn.execute(
            "PRAGMA page_count"
        ).fetchone()[0])

        print("FREELIST_COUNT:", conn.execute(
            "PRAGMA freelist_count"
        ).fetchone()[0])

        tables = {
            row[0] for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
        }

        print("\nMIGRATION LEDGER:")
        if "schema_migrations" in tables:
            rows = conn.execute(
                "SELECT version, name FROM schema_migrations ORDER BY version"
            ).fetchall()
            for row in rows:
                print(row)
        else:
            print("NOT FOUND")

        print("\nROW COUNTS:")
        for table in TABLES_TO_COUNT:
            if table in tables:
                count = conn.execute(
                    f'SELECT COUNT(*) FROM "{table}"'
                ).fetchone()[0]
                print(f"{table}: {count}")
            else:
                print(f"{table}: NOT FOUND")

        print("\nALL TABLES:")
        print(", ".join(sorted(tables)))

    finally:
        conn.close()
