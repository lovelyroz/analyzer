(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_inspect_database_migration_state.py `
>>   src\tests\test_migration_connection_transactions.py `
>>   src\tests\test_migration_2_foreign_key_retrofit.py
...F..............                                                                                               [100%]
====================================================== FAILURES =======================================================
_________________________________ test_inspector_checks_verified_pre_v9_prefix_names __________________________________

capsys = <_pytest.capture.CaptureFixture object at 0x0000016E41AD7140>

    def test_inspector_checks_verified_pre_v9_prefix_names(capsys):
        connection = sqlite3.connect(":memory:")
        try:
            connection.execute(
                "CREATE TABLE schema_migrations "
                "(version INTEGER NOT NULL, name TEXT NOT NULL, applied_at TEXT)"
            )
            connection.executemany(
                "INSERT INTO schema_migrations(version, name, applied_at) VALUES (?, ?, ?)",
                [
                    (1, "baseline_schema", "2026-01-01"),
                    (2, "unverified_prefix_name", "2026-01-01"),
                    (9, "canonical_jalali_excel_writer", "2026-01-01"),
                ],
            )

>           _print_ledger(connection, ["schema_migrations"])

src\tests\test_inspect_database_migration_state.py:115:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

connection = <sqlite3.Connection object at 0x0000016E403C1030>, tables = ['schema_migrations']

    def _print_ledger(connection: sqlite3.Connection,
                      tables: list[str]) -> list[tuple[Any, ...]]:
        print("\n=== SCHEMA MIGRATION LEDGER ===")
        if "schema_migrations" not in tables:
            print("schema_migrations: ABSENT")
            return []
        rows = connection.execute(
            "SELECT version, name, applied_at FROM schema_migrations ORDER BY version"
        ).fetchall()
>       ledger = [(row["version"], row["name"], row["applied_at"]) for row in rows]
                   ^^^^^^^^^^^^^^
E       TypeError: tuple indices must be integers or slices, not str

src\scripts\inspect_database_migration_state.py:223: TypeError
------------------------------------------------ Captured stdout call -------------------------------------------------

=== SCHEMA MIGRATION LEDGER ===
=============================================== short test summary info ===============================================
FAILED src/tests/test_inspect_database_migration_state.py::test_inspector_checks_verified_pre_v9_prefix_names - TypeError: tuple indices must be integers or slices, not str
1 failed, 17 passed in 1.48s