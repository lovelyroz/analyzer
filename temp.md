(analyzer) PS D:\winprojects\analyzer> pytest -q src/tests/test_migration_2_foreign_key_retrofit.py::test_retrofit_adds_exact_foreign_keys_and_preserves_rows_objects_and_actions
.                                                                                                                [100%]
1 passed in 0.71s
(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w1 src/tests/test_schema_integrity_parity.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_template_catalog_repository.py src/tests/test_migration_2_foreign_key_retrofit.py
................................................................................................................ [ 56%]
.....................................................................................F                           [100%]
====================================================== FAILURES =======================================================
_____________________________ test_retrofit_and_ledger_roll_back_together_on_interruption _____________________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w1/test_retrofit_and_ledger_roll_0')

    def test_retrofit_and_ledger_roll_back_together_on_interruption(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'retrofit_rollback.sqlite'}")
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "CREATE TABLE financial_metrics (metric_id INTEGER PRIMARY KEY, parent_metric_id INTEGER)"
            )
            connection.exec_driver_sql(
                "CREATE TABLE raw_financial_facts (raw_fact_id INTEGER PRIMARY KEY)"
            )
            connection.exec_driver_sql(
                "CREATE TABLE mapping_decisions (mapping_decision_id INTEGER PRIMARY KEY)"
            )
            connection.exec_driver_sql(
                "CREATE TABLE normalized_financial_facts (fact_id INTEGER PRIMARY KEY, "
                "raw_fact_id INTEGER, mapping_decision_id INTEGER)"
            )
            connection.exec_driver_sql(
                "CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, "
                "name TEXT NOT NULL, applied_at DATETIME NOT NULL)"
            )
            connection.exec_driver_sql("INSERT INTO financial_metrics VALUES (1,NULL)")
            connection.exec_driver_sql("INSERT INTO financial_metrics VALUES (2,1)")
            connection.exec_driver_sql("INSERT INTO raw_financial_facts VALUES (3)")
            connection.exec_driver_sql("INSERT INTO mapping_decisions VALUES (4)")
            connection.exec_driver_sql(
                "INSERT INTO normalized_financial_facts VALUES (5,3,4)"
            )

        def fail_after_rebuild(connection):
            migration_runner._apply_migration_2_foreign_key_retrofit_connection(connection)
            raise RuntimeError("SIMULATED_MIGRATION_INTERRUPTION")

        migration = Migration(
            99, "simulated_fk_retrofit_interruption",
            apply_connection=fail_after_rebuild,
            sqlite_foreign_keys_off=True,
        )
        with pytest.raises(RuntimeError, match="SIMULATED_MIGRATION_INTERRUPTION"):
            migration_runner._execute_connection_migration(engine, migration)

        with engine.connect() as connection:
            assert connection.exec_driver_sql(
                "SELECT metric_id,parent_metric_id FROM financial_metrics ORDER BY metric_id"
            ).all() == [(1, None), (2, 1)]
            assert connection.exec_driver_sql(
                "SELECT fact_id,raw_fact_id,mapping_decision_id FROM normalized_financial_facts"
            ).all() == [(5, 3, 4)]
            assert not any(
                row["from"] == "parent_metric_id"
                for row in _fk_rows(connection, "financial_metrics")
            )
            assert not any(
                row["from"] in {"raw_fact_id", "mapping_decision_id"}
                for row in _fk_rows(connection, "normalized_financial_facts")
            )
            assert connection.exec_driver_sql(
                "SELECT 1 FROM sqlite_master WHERE name LIKE '__db_mig_003_%'"
            ).first() is None
            assert connection.exec_driver_sql(
                "SELECT COUNT(*) FROM schema_migrations"
            ).scalar_one() == 0
>           assert connection.exec_driver_sql("PRAGMA foreign_keys").scalar_one() == 1
E           AssertionError: assert 0 == 1
E            +  where 0 = scalar_one()
E            +    where scalar_one = <sqlalchemy.engine.cursor.CursorResult object at 0x000001EE521BE740>.scalar_one
E            +      where <sqlalchemy.engine.cursor.CursorResult object at 0x000001EE521BE740> = exec_driver_sql('PRAGMA foreign_keys')
E            +        where exec_driver_sql = <sqlalchemy.engine.base.Connection object at 0x000001EE524C8EF0>.exec_driver_sql

src\tests\test_migration_2_foreign_key_retrofit.py:336: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_migration_2_foreign_key_retrofit.py::test_retrofit_and_ledger_roll_back_together_on_interruption - AssertionError: assert 0 == 1
1 failed, 197 passed in 1062.26s (0:17:42)