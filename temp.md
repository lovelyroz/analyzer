(analyzer) PS D:\winprojects\analyzer> pytest -q src/tests/test_migration_2_foreign_key_retrofit.py::test_retrofit_adds_exact_foreign_keys_and_preserves_rows_objects_and_actions
F                                                                                                                [100%]
====================================================== FAILURES =======================================================
____________________ test_retrofit_adds_exact_foreign_keys_and_preserves_rows_objects_and_actions _____________________

self = <sqlalchemy.engine.base.Connection object at 0x000002376DC99370>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000023771EC9730>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000023771ECAE70>
statement = 'ALTER TABLE "__db_mig_003_financial_metrics_new" RENAME TO "financial_metrics"', parameters = [()]

    def _exec_single_context(
        self,
        dialect: Dialect,
        context: ExecutionContext,
        statement: Union[str, Compiled],
        parameters: Optional[_AnyMultiExecuteParams],
    ) -> CursorResult[Any]:
        """continue the _execute_context() method for a single DBAPI
        cursor.execute() or cursor.executemany() call.

        """
        if dialect.bind_typing is BindTyping.SETINPUTSIZES:
            generic_setinputsizes = context._prepare_set_input_sizes()

            if generic_setinputsizes:
                try:
                    dialect.do_set_input_sizes(
                        context.cursor, generic_setinputsizes, context
                    )
                except BaseException as e:
                    self._handle_dbapi_exception(
                        e, str(statement), parameters, None, context
                    )

        cursor, str_statement, parameters = (
            context.cursor,
            context.statement,
            context.parameters,
        )

        effective_parameters: Optional[_AnyExecuteParams]

        if not context.executemany:
            effective_parameters = parameters[0]
        else:
            effective_parameters = parameters

        if self._has_events or self.engine._has_events:
            for fn in self.dispatch.before_cursor_execute:
                str_statement, effective_parameters = fn(
                    self,
                    cursor,
                    str_statement,
                    effective_parameters,
                    context,
                    context.executemany,
                )

        if self._echo:
            self._log_info(str_statement)

            stats = context._get_cache_stats()

            if not self.engine.hide_parameters:
                self._log_info(
                    "[%s] %r",
                    stats,
                    sql_util._repr_params(
                        effective_parameters,
                        batches=10,
                        ismulti=context.executemany,
                    ),
                )
            else:
                self._log_info(
                    "[%s] [SQL parameters hidden due to hide_parameters=True]",
                    stats,
                )

        evt_handled: bool = False
        try:
            if context.execute_style is ExecuteStyle.EXECUTEMANY:
                effective_parameters = cast(
                    "_CoreMultiExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_executemany:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_executemany(
                        cursor,
                        str_statement,
                        effective_parameters,
                        context,
                    )
            elif not effective_parameters and context.no_parameters:
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute_no_params:
                        if fn(cursor, str_statement, context):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_execute_no_params(
                        cursor, str_statement, context
                    )
            else:
                effective_parameters = cast(
                    "_CoreSingleExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
>                   self.dialect.do_execute(
                        cursor, str_statement, effective_parameters, context
                    )

Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000023771EC9730>
cursor = <sqlite3.Cursor object at 0x0000023771EAB540>
statement = 'ALTER TABLE "__db_mig_003_financial_metrics_new" RENAME TO "financial_metrics"', parameters = ()
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000023771ECAE70>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.OperationalError: error in view v_metric_extension: no such table: main.financial_metrics

Lib\site-packages\sqlalchemy\engine\default.py:952: OperationalError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-249/test_retrofit_adds_exact_forei0')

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
src\migrations\runner.py:2621: in _execute_connection_migration
    migration.apply_connection(connection)
src\migrations\runner.py:2546: in _apply_migration_2_foreign_key_retrofit_connection
    connection.exec_driver_sql(f'ALTER TABLE "{temp}" RENAME TO "{table}"')
Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
    ret = self._execute_context(
Lib\site-packages\sqlalchemy\engine\base.py:1848: in _execute_context
    return self._exec_single_context(
Lib\site-packages\sqlalchemy\engine\base.py:1988: in _exec_single_context
    self._handle_dbapi_exception(
Lib\site-packages\sqlalchemy\engine\base.py:2365: in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
Lib\site-packages\sqlalchemy\engine\base.py:1969: in _exec_single_context
    self.dialect.do_execute(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000023771EC9730>
cursor = <sqlite3.Cursor object at 0x0000023771EAB540>
statement = 'ALTER TABLE "__db_mig_003_financial_metrics_new" RENAME TO "financial_metrics"', parameters = ()
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000023771ECAE70>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) error in view v_metric_extension: no such table: main.financial_metrics
E       [SQL: ALTER TABLE "__db_mig_003_financial_metrics_new" RENAME TO "financial_metrics"]
E       (Background on this error at: https://sqlalche.me/e/20/e3q8)

Lib\site-packages\sqlalchemy\engine\default.py:952: OperationalError
=============================================== short test summary info ===============================================
FAILED src/tests/test_migration_2_foreign_key_retrofit.py::test_retrofit_adds_exact_foreign_keys_and_preserves_rows_objects_and_actions - sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) error in view v_metric_extension: no such table: main.f...
1 failed in 1.51s