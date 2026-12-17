(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w1 src/tests/test_schema_integrity_parity.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_template_catalog_repository.py
................................................................................................................ [ 58%]
...............................................................................                                  [100%]
191 passed in 22842.40s (6:20:42)
(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w1 src/tests/test_schema_integrity_parity.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_template_catalog_repository.py src/tests/test_migration_2_foreign_key_retrofit.py
................................................................................................................ [ 56%]
...............................................................................F....FF                           [100%]
====================================================== FAILURES =======================================================
____________________ test_retrofit_adds_exact_foreign_keys_and_preserves_rows_objects_and_actions _____________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w1/test_retrofit_adds_exact_forei0')

    def test_retrofit_adds_exact_foreign_keys_and_preserves_rows_objects_and_actions(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'fk_retrofit.sqlite'}")
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "CREATE TABLE financial_metrics (metric_id INTEGER PRIMARY KEY AUTOINCREMENT, "
                "metric_code TEXT NOT NULL, parent_metric_id INTEGER, extension_note TEXT)"
            )
            connection.exec_driver_sql(
                "CREATE TABLE raw_financial_facts (raw_fact_id INTEGER PRIMARY KEY)"
            )
            connection.exec_driver_sql(
                "CREATE TABLE mapping_decisions (mapping_decision_id INTEGER PRIMARY KEY)"
            )
            connection.exec_driver_sql(
                "CREATE TABLE normalized_financial_facts (fact_id INTEGER PRIMARY KEY AUTOINCREMENT, "
                "raw_fact_id INTEGER, mapping_decision_id INTEGER, extension_note TEXT)"
            )
            connection.exec_driver_sql(
                "CREATE INDEX ix_financial_metrics_extension ON financial_metrics(extension_note)"
            )
            connection.exec_driver_sql(
                "CREATE INDEX ix_normalized_extension ON normalized_financial_facts(extension_note)"
            )
            connection.exec_driver_sql(
                "CREATE TRIGGER trg_financial_metrics_audit AFTER UPDATE ON financial_metrics "
                "BEGIN SELECT 1; END"
            )
            connection.exec_driver_sql(
                "CREATE TRIGGER trg_normalized_audit AFTER UPDATE ON normalized_financial_facts "
                "BEGIN SELECT 1; END"
            )
            connection.exec_driver_sql(
                "CREATE VIEW v_metric_extension AS "
                "SELECT metric_id,extension_note FROM financial_metrics"
            )
            connection.exec_driver_sql(
                "CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, "
                "name TEXT NOT NULL, applied_at DATETIME NOT NULL)"
            )
            connection.exec_driver_sql(
                "INSERT INTO financial_metrics VALUES (10,'PARENT',NULL,'keep-parent')"
            )
            connection.exec_driver_sql(
                "INSERT INTO financial_metrics VALUES (11,'CHILD',10,'keep-child')"
            )
            connection.exec_driver_sql("INSERT INTO raw_financial_facts VALUES (20)")
            connection.exec_driver_sql("INSERT INTO mapping_decisions VALUES (30)")
            connection.exec_driver_sql(
                "INSERT INTO normalized_financial_facts VALUES (40,20,30,'keep-fact')"
            )
            connection.exec_driver_sql(
                "UPDATE sqlite_sequence SET seq=500 WHERE name='financial_metrics'"
            )
            connection.exec_driver_sql(
                "UPDATE sqlite_sequence SET seq=600 WHERE name='normalized_financial_facts'"
            )

        with engine.connect() as connection:
            connection.connection.driver_connection.execute("PRAGMA foreign_keys=ON")
            connection.commit()
>       migration_runner._execute_connection_migration(
            engine,
            Migration(
                77, "test_fk_retrofit",
                apply_connection=migration_runner._apply_migration_2_foreign_key_retrofit_connection,
                sqlite_foreign_keys_off=True,
            ),
        )

src\tests\test_migration_2_foreign_key_retrofit.py:75:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:2620: in _execute_connection_migration
    migration.apply_connection(connection)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

connection = <sqlalchemy.engine.base.Connection object at 0x000001D74DA07E00>

    def _apply_migration_2_foreign_key_retrofit_connection(connection: Connection) -> None:
        """Install Migration-2's three missing physical SQLite foreign keys."""
        if connection.dialect.name != "sqlite":
            raise RuntimeError("MIGRATION_20_FK_RETROFIT_REQUIRES_SQLITE")
        expected = (
            ("financial_metrics", "parent_metric_id", "financial_metrics", "metric_id", "SET NULL"),
            ("normalized_financial_facts", "raw_fact_id", "raw_financial_facts", "raw_fact_id", "NO ACTION"),
            ("normalized_financial_facts", "mapping_decision_id", "mapping_decisions", "mapping_decision_id", "NO ACTION"),
        )
        inspector = inspect(connection)
        tables = set(inspector.get_table_names())
        required = {"financial_metrics", "normalized_financial_facts", "raw_financial_facts", "mapping_decisions"}
        if not required.issubset(tables):
            raise RuntimeError("MIGRATION_20_FK_RETROFIT_SCHEMA_INCOMPLETE")
        orphan_details = []
        for source, column, target, target_column, _action in expected:
            source_columns = {c["name"] for c in inspector.get_columns(source)}
            target_columns = {c["name"] for c in inspector.get_columns(target)}
            if column not in source_columns or target_column not in target_columns:
                raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_COLUMN_MISSING: {source}.{column}")
            orphan = connection.exec_driver_sql(
                f'SELECT s."{column}" FROM "{source}" s LEFT JOIN "{target}" t '
                f'ON t."{target_column}"=s."{column}" '
                f'WHERE s."{column}" IS NOT NULL AND t."{target_column}" IS NULL LIMIT 1'
            ).first()
            if orphan:
                orphan_details.append(f"{source}.{column}={orphan[0]!r}")
        if orphan_details:
            raise RuntimeError(
                "MIGRATION_20_FK_RETROFIT_ORPHAN: "
                + ", ".join(orphan_details)
                + "; no schema changes made."
            )

        def foreign_keys(table):
            return connection.exec_driver_sql(f'PRAGMA foreign_key_list("{table}")').mappings().all()

        missing = {}
        for table in ("financial_metrics", "normalized_financial_facts"):
            rows = foreign_keys(table)
            missing[table] = []
            for source, column, target, target_column, action in expected:
                if source != table:
                    continue
                matches = [r for r in rows if r["from"] == column]
                if matches:
                    if len(matches) != 1 or (
                        matches[0]["table"] != target or matches[0]["to"] != target_column
                        or matches[0]["on_delete"].upper() != action
                    ):
                        raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_CONFLICTING_FK: {table}.{column}")
                else:
                    missing[table].append((column, target, target_column, action))
        if not any(missing.values()):
            return

        snapshots = {}
        for table in missing:
            row = connection.exec_driver_sql(
                "SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)
            ).first()
            if not row or not row[0]:
                raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_TABLE_SQL_UNAVAILABLE: {table}")
            objects = connection.exec_driver_sql(
                "SELECT type,name,sql FROM sqlite_master WHERE tbl_name=? "
                "AND type IN ('index','trigger') AND sql IS NOT NULL ORDER BY type,name",
                (table,),
            ).all()
            sequence_value = None
>           if has_sequence:
               ^^^^^^^^^^^^
E           UnboundLocalError: cannot access local variable 'has_sequence' where it is not associated with a value

src\migrations\runner.py:2475: UnboundLocalError
_______________________________ test_retrofit_rejects_unresolvable_view_before_rebuild ________________________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w1/test_retrofit_rejects_unresolv0')

    def test_retrofit_rejects_unresolvable_view_before_rebuild(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'bad_view.sqlite'}")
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
                "CREATE VIEW broken_dependency AS SELECT * FROM absent_dependency_table"
            )
        with engine.connect() as connection:
            raw = connection.connection.driver_connection
            raw.execute("PRAGMA foreign_keys=OFF")
            transaction = connection.begin()
            with pytest.raises(RuntimeError, match="MIGRATION_20_FK_RETROFIT_VIEW_UNRESOLVABLE"):
>               migration_runner._apply_migration_2_foreign_key_retrofit_connection(connection)

src\tests\test_migration_2_foreign_key_retrofit.py:261:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

connection = <sqlalchemy.engine.base.Connection object at 0x000001D74D01F320>

    def _apply_migration_2_foreign_key_retrofit_connection(connection: Connection) -> None:
        """Install Migration-2's three missing physical SQLite foreign keys."""
        if connection.dialect.name != "sqlite":
            raise RuntimeError("MIGRATION_20_FK_RETROFIT_REQUIRES_SQLITE")
        expected = (
            ("financial_metrics", "parent_metric_id", "financial_metrics", "metric_id", "SET NULL"),
            ("normalized_financial_facts", "raw_fact_id", "raw_financial_facts", "raw_fact_id", "NO ACTION"),
            ("normalized_financial_facts", "mapping_decision_id", "mapping_decisions", "mapping_decision_id", "NO ACTION"),
        )
        inspector = inspect(connection)
        tables = set(inspector.get_table_names())
        required = {"financial_metrics", "normalized_financial_facts", "raw_financial_facts", "mapping_decisions"}
        if not required.issubset(tables):
            raise RuntimeError("MIGRATION_20_FK_RETROFIT_SCHEMA_INCOMPLETE")
        orphan_details = []
        for source, column, target, target_column, _action in expected:
            source_columns = {c["name"] for c in inspector.get_columns(source)}
            target_columns = {c["name"] for c in inspector.get_columns(target)}
            if column not in source_columns or target_column not in target_columns:
                raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_COLUMN_MISSING: {source}.{column}")
            orphan = connection.exec_driver_sql(
                f'SELECT s."{column}" FROM "{source}" s LEFT JOIN "{target}" t '
                f'ON t."{target_column}"=s."{column}" '
                f'WHERE s."{column}" IS NOT NULL AND t."{target_column}" IS NULL LIMIT 1'
            ).first()
            if orphan:
                orphan_details.append(f"{source}.{column}={orphan[0]!r}")
        if orphan_details:
            raise RuntimeError(
                "MIGRATION_20_FK_RETROFIT_ORPHAN: "
                + ", ".join(orphan_details)
                + "; no schema changes made."
            )

        def foreign_keys(table):
            return connection.exec_driver_sql(f'PRAGMA foreign_key_list("{table}")').mappings().all()

        missing = {}
        for table in ("financial_metrics", "normalized_financial_facts"):
            rows = foreign_keys(table)
            missing[table] = []
            for source, column, target, target_column, action in expected:
                if source != table:
                    continue
                matches = [r for r in rows if r["from"] == column]
                if matches:
                    if len(matches) != 1 or (
                        matches[0]["table"] != target or matches[0]["to"] != target_column
                        or matches[0]["on_delete"].upper() != action
                    ):
                        raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_CONFLICTING_FK: {table}.{column}")
                else:
                    missing[table].append((column, target, target_column, action))
        if not any(missing.values()):
            return

        snapshots = {}
        for table in missing:
            row = connection.exec_driver_sql(
                "SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)
            ).first()
            if not row or not row[0]:
                raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_TABLE_SQL_UNAVAILABLE: {table}")
            objects = connection.exec_driver_sql(
                "SELECT type,name,sql FROM sqlite_master WHERE tbl_name=? "
                "AND type IN ('index','trigger') AND sql IS NOT NULL ORDER BY type,name",
                (table,),
            ).all()
            sequence_value = None
>           if has_sequence:
               ^^^^^^^^^^^^
E           UnboundLocalError: cannot access local variable 'has_sequence' where it is not associated with a value

src\migrations\runner.py:2475: UnboundLocalError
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
>           migration_runner._execute_connection_migration(engine, migration)

src\tests\test_migration_2_foreign_key_retrofit.py:313:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:2620: in _execute_connection_migration
    migration.apply_connection(connection)
src\tests\test_migration_2_foreign_key_retrofit.py:304: in fail_after_rebuild
    migration_runner._apply_migration_2_foreign_key_retrofit_connection(connection)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

connection = <sqlalchemy.engine.base.Connection object at 0x000001D74DDFDDC0>

    def _apply_migration_2_foreign_key_retrofit_connection(connection: Connection) -> None:
        """Install Migration-2's three missing physical SQLite foreign keys."""
        if connection.dialect.name != "sqlite":
            raise RuntimeError("MIGRATION_20_FK_RETROFIT_REQUIRES_SQLITE")
        expected = (
            ("financial_metrics", "parent_metric_id", "financial_metrics", "metric_id", "SET NULL"),
            ("normalized_financial_facts", "raw_fact_id", "raw_financial_facts", "raw_fact_id", "NO ACTION"),
            ("normalized_financial_facts", "mapping_decision_id", "mapping_decisions", "mapping_decision_id", "NO ACTION"),
        )
        inspector = inspect(connection)
        tables = set(inspector.get_table_names())
        required = {"financial_metrics", "normalized_financial_facts", "raw_financial_facts", "mapping_decisions"}
        if not required.issubset(tables):
            raise RuntimeError("MIGRATION_20_FK_RETROFIT_SCHEMA_INCOMPLETE")
        orphan_details = []
        for source, column, target, target_column, _action in expected:
            source_columns = {c["name"] for c in inspector.get_columns(source)}
            target_columns = {c["name"] for c in inspector.get_columns(target)}
            if column not in source_columns or target_column not in target_columns:
                raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_COLUMN_MISSING: {source}.{column}")
            orphan = connection.exec_driver_sql(
                f'SELECT s."{column}" FROM "{source}" s LEFT JOIN "{target}" t '
                f'ON t."{target_column}"=s."{column}" '
                f'WHERE s."{column}" IS NOT NULL AND t."{target_column}" IS NULL LIMIT 1'
            ).first()
            if orphan:
                orphan_details.append(f"{source}.{column}={orphan[0]!r}")
        if orphan_details:
            raise RuntimeError(
                "MIGRATION_20_FK_RETROFIT_ORPHAN: "
                + ", ".join(orphan_details)
                + "; no schema changes made."
            )

        def foreign_keys(table):
            return connection.exec_driver_sql(f'PRAGMA foreign_key_list("{table}")').mappings().all()

        missing = {}
        for table in ("financial_metrics", "normalized_financial_facts"):
            rows = foreign_keys(table)
            missing[table] = []
            for source, column, target, target_column, action in expected:
                if source != table:
                    continue
                matches = [r for r in rows if r["from"] == column]
                if matches:
                    if len(matches) != 1 or (
                        matches[0]["table"] != target or matches[0]["to"] != target_column
                        or matches[0]["on_delete"].upper() != action
                    ):
                        raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_CONFLICTING_FK: {table}.{column}")
                else:
                    missing[table].append((column, target, target_column, action))
        if not any(missing.values()):
            return

        snapshots = {}
        for table in missing:
            row = connection.exec_driver_sql(
                "SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)
            ).first()
            if not row or not row[0]:
                raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_TABLE_SQL_UNAVAILABLE: {table}")
            objects = connection.exec_driver_sql(
                "SELECT type,name,sql FROM sqlite_master WHERE tbl_name=? "
                "AND type IN ('index','trigger') AND sql IS NOT NULL ORDER BY type,name",
                (table,),
            ).all()
            sequence_value = None
>           if has_sequence:
               ^^^^^^^^^^^^
E           UnboundLocalError: cannot access local variable 'has_sequence' where it is not associated with a value

src\migrations\runner.py:2475: UnboundLocalError
=============================================== short test summary info ===============================================
FAILED src/tests/test_migration_2_foreign_key_retrofit.py::test_retrofit_adds_exact_foreign_keys_and_preserves_rows_objects_and_actions - UnboundLocalError: cannot access local variable 'has_sequence' where it is not associated with a value
FAILED src/tests/test_migration_2_foreign_key_retrofit.py::test_retrofit_rejects_unresolvable_view_before_rebuild - UnboundLocalError: cannot access local variable 'has_sequence' where it is not associated with a value
FAILED src/tests/test_migration_2_foreign_key_retrofit.py::test_retrofit_and_ledger_roll_back_together_on_interruption - UnboundLocalError: cannot access local variable 'has_sequence' where it is not associated with a value
3 failed, 195 passed in 974.37s (0:16:14)