(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_recovery_drill src\tests\test_sqlite_migration_safety.py
........F                                                                                                        [100%]
====================================================== FAILURES =======================================================
______________________ test_disposable_backup_mutate_restore_recovery_drill_verifies_exact_state ______________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_w4_recovery_drill/test_disposable_backup_mutate_0')

    def test_disposable_backup_mutate_restore_recovery_drill_verifies_exact_state(tmp_path):
        source = tmp_path / "recovery-source.db"
        backup = tmp_path / "recovery-backup.db"
        target = tmp_path / "recovery-target.db"
        safety_copy = tmp_path / "recovery-target-before-restore.db"

        with sqlite3.connect(source) as connection:
            connection.execute("PRAGMA foreign_keys=ON")
            connection.execute("CREATE TABLE parent (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)")
            connection.execute(
                "CREATE TABLE child (id INTEGER PRIMARY KEY, parent_id INTEGER NOT NULL "
                "REFERENCES parent(id), payload TEXT NOT NULL)"
            )
            connection.execute("INSERT INTO parent(id,payload) VALUES (1,'approved-parent')")
            connection.execute(
                "INSERT INTO child(id,parent_id,payload) VALUES (10,1,'approved-child')"
            )
            connection.execute(
                "CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name TEXT NOT NULL, applied_at TEXT NOT NULL)"
            )
            connection.execute(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (13,'valid_jalali_and_derived_input_guards_after_legacy_v9','now')"
            )

        source_hash_before = safety.sha256_file(source)
        source_report = safety.verify_database(source)
        backup_report = safety.backup_database(source, backup)
        assert safety.sha256_file(source) == source_hash_before
        assert backup_report["ledger"] == source_report["ledger"]

        make_db(target, "pre-restore-target")
        target_hash_before = safety.sha256_file(target)
        result = safety.restore_database(
            backup,
            target,
            expected_backup_sha256=str(backup_report["sha256"]),
            safety_copy=safety_copy,
        )

        assert result["restored_sha256"] == backup_report["sha256"]
        assert safety.sha256_file(source) == source_hash_before
        assert safety.sha256_file(target) == backup_report["sha256"]
>       assert safety.sha256_file(safety_copy) == target_hash_before
E       AssertionError: assert 'f3d601a82e01...e50e8c123ff38' == '4b538d0e6ce9...cab6a756b308c'
E
E         - 4b538d0e6ce96f01740127b2da51656fd8a571f7bd33426de9ecab6a756b308c
E         + f3d601a82e018eca138deb3c61c52b7e22e0213de38ce8fb063e50e8c123ff38

src\tests\test_sqlite_migration_safety.py:209: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_sqlite_migration_safety.py::test_disposable_backup_mutate_restore_recovery_drill_verifies_exact_state - AssertionError: assert 'f3d601a82e01...e50e8c123ff38' == '4b538d0e6ce9...cab6a756b308c'
1 failed, 8 passed in 12.42s