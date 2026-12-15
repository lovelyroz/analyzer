(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_forecast_trigger src\tests\test_stage1_database_integrity.py
..........FF....                                                                                                 [100%]
====================================================== FAILURES =======================================================
_ test_final_forecast_removal_fails_closed_on_external_dependencies[CREATE TRIGGER external_forecast_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_versions DEFAULT VALUES; END-FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER] _

self = <sqlalchemy.engine.base.Connection object at 0x000002012C1FD0A0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002012C21DBE0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002012C21D850>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002012C21D5E0>, parameters = [()]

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

.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002012C21DBE0>
cursor = <sqlite3.Cursor object at 0x000002012C183C40>
statement = 'CREATE TRIGGER external_forecast_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_versions DEFAULT VALUES; END'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002012C21D850>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.OperationalError: near "DEFAULT": syntax error

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: OperationalError

The above exception was the direct cause of the following exception:

dependency_ddl = 'CREATE TRIGGER external_forecast_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_versions DEFAULT VALUES; END'
expected_error = 'FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER'

    @pytest.mark.parametrize("dependency_ddl,expected_error", [
        (
            "CREATE TABLE external_forecast_ref (id INTEGER PRIMARY KEY, forecast_id INTEGER "
            "REFERENCES forecast_versions(forecast_version_id))",
            "FORECAST_OUTPUT_DROP_EXTERNAL_FOREIGN_KEY",
        ),
        (
            "CREATE VIEW external_forecast_view AS SELECT forecast_version_id FROM forecast_versions",
            "FORECAST_OUTPUT_DROP_EXTERNAL_VIEW",
        ),
        (
            "CREATE TRIGGER external_forecast_trigger AFTER INSERT ON external_trigger_host "
            "BEGIN SELECT forecast_version_id FROM forecast_versions LIMIT 1; END",
            "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
        ),
        (
            "CREATE TRIGGER external_forecast_insert_trigger AFTER INSERT ON external_trigger_host "
            "BEGIN INSERT INTO forecast_versions DEFAULT VALUES; END",
            "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
        ),
        (
            "CREATE TRIGGER external_forecast_input_insert_trigger AFTER INSERT ON external_trigger_host "
            "BEGIN INSERT INTO forecast_input_refs DEFAULT VALUES; END",
            "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
        ),
        (
            "CREATE TRIGGER external_forecast_update_trigger AFTER INSERT ON external_trigger_host "
            "BEGIN UPDATE forecast_versions SET forecast_version_id=forecast_version_id; END",
            "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
        ),
        (
            "CREATE TRIGGER external_forecast_delete_trigger AFTER INSERT ON external_trigger_host "
            "BEGIN DELETE FROM forecast_input_refs; END",
            "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
        ),
    ])
    def test_final_forecast_removal_fails_closed_on_external_dependencies(dependency_ddl, expected_error):
        engine = create_engine("sqlite:///:memory:")
        LegacyForecastBase.metadata.create_all(bind=engine, tables=[
            LegacyForecastBase.metadata.tables["forecast_versions"],
            LegacyForecastBase.metadata.tables["forecast_input_refs"],
        ])
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE external_trigger_host (id INTEGER PRIMARY KEY)"))
            connection.execute(text("INSERT INTO external_trigger_host (id) VALUES (1)"))
>           connection.execute(text(dependency_ddl))

src\tests\test_stage1_database_integrity.py:280:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1421: in execute
    return meth(
.venv\Lib\site-packages\sqlalchemy\sql\elements.py:526: in _execute_on_connection
    return connection._execute_clauseelement(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1643: in _execute_clauseelement
    ret = self._execute_context(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1848: in _execute_context
    return self._exec_single_context(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1988: in _exec_single_context
    self._handle_dbapi_exception(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:2365: in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969: in _exec_single_context
    self.dialect.do_execute(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002012C21DBE0>
cursor = <sqlite3.Cursor object at 0x000002012C183C40>
statement = 'CREATE TRIGGER external_forecast_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_versions DEFAULT VALUES; END'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002012C21D850>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) near "DEFAULT": syntax error
E       [SQL: CREATE TRIGGER external_forecast_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_versions DEFAULT VALUES; END]
E       (Background on this error at: https://sqlalche.me/e/20/e3q8)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: OperationalError
_ test_final_forecast_removal_fails_closed_on_external_dependencies[CREATE TRIGGER external_forecast_input_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_input_refs DEFAULT VALUES; END-FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER] _

self = <sqlalchemy.engine.base.Connection object at 0x000002012C1E6A50>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002012C1E6930>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002012C1E5310>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002012C1E54C0>, parameters = [()]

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

.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002012C1E6930>
cursor = <sqlite3.Cursor object at 0x000002012C0D21C0>
statement = 'CREATE TRIGGER external_forecast_input_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_input_refs DEFAULT VALUES; END'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002012C1E5310>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.OperationalError: near "DEFAULT": syntax error

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: OperationalError

The above exception was the direct cause of the following exception:

dependency_ddl = 'CREATE TRIGGER external_forecast_input_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_input_refs DEFAULT VALUES; END'
expected_error = 'FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER'

    @pytest.mark.parametrize("dependency_ddl,expected_error", [
        (
            "CREATE TABLE external_forecast_ref (id INTEGER PRIMARY KEY, forecast_id INTEGER "
            "REFERENCES forecast_versions(forecast_version_id))",
            "FORECAST_OUTPUT_DROP_EXTERNAL_FOREIGN_KEY",
        ),
        (
            "CREATE VIEW external_forecast_view AS SELECT forecast_version_id FROM forecast_versions",
            "FORECAST_OUTPUT_DROP_EXTERNAL_VIEW",
        ),
        (
            "CREATE TRIGGER external_forecast_trigger AFTER INSERT ON external_trigger_host "
            "BEGIN SELECT forecast_version_id FROM forecast_versions LIMIT 1; END",
            "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
        ),
        (
            "CREATE TRIGGER external_forecast_insert_trigger AFTER INSERT ON external_trigger_host "
            "BEGIN INSERT INTO forecast_versions DEFAULT VALUES; END",
            "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
        ),
        (
            "CREATE TRIGGER external_forecast_input_insert_trigger AFTER INSERT ON external_trigger_host "
            "BEGIN INSERT INTO forecast_input_refs DEFAULT VALUES; END",
            "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
        ),
        (
            "CREATE TRIGGER external_forecast_update_trigger AFTER INSERT ON external_trigger_host "
            "BEGIN UPDATE forecast_versions SET forecast_version_id=forecast_version_id; END",
            "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
        ),
        (
            "CREATE TRIGGER external_forecast_delete_trigger AFTER INSERT ON external_trigger_host "
            "BEGIN DELETE FROM forecast_input_refs; END",
            "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
        ),
    ])
    def test_final_forecast_removal_fails_closed_on_external_dependencies(dependency_ddl, expected_error):
        engine = create_engine("sqlite:///:memory:")
        LegacyForecastBase.metadata.create_all(bind=engine, tables=[
            LegacyForecastBase.metadata.tables["forecast_versions"],
            LegacyForecastBase.metadata.tables["forecast_input_refs"],
        ])
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE external_trigger_host (id INTEGER PRIMARY KEY)"))
            connection.execute(text("INSERT INTO external_trigger_host (id) VALUES (1)"))
>           connection.execute(text(dependency_ddl))

src\tests\test_stage1_database_integrity.py:280:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1421: in execute
    return meth(
.venv\Lib\site-packages\sqlalchemy\sql\elements.py:526: in _execute_on_connection
    return connection._execute_clauseelement(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1643: in _execute_clauseelement
    ret = self._execute_context(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1848: in _execute_context
    return self._exec_single_context(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1988: in _exec_single_context
    self._handle_dbapi_exception(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:2365: in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969: in _exec_single_context
    self.dialect.do_execute(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002012C1E6930>
cursor = <sqlite3.Cursor object at 0x000002012C0D21C0>
statement = 'CREATE TRIGGER external_forecast_input_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_input_refs DEFAULT VALUES; END'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002012C1E5310>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) near "DEFAULT": syntax error
E       [SQL: CREATE TRIGGER external_forecast_input_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_input_refs DEFAULT VALUES; END]
E       (Background on this error at: https://sqlalche.me/e/20/e3q8)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: OperationalError
=============================================== short test summary info ===============================================
FAILED src/tests/test_stage1_database_integrity.py::test_final_forecast_removal_fails_closed_on_external_dependencies[CREATE TRIGGER external_forecast_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_versions DEFAULT VALUES; END-FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER] - sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) near "DEFAULT": syntax error
FAILED src/tests/test_stage1_database_integrity.py::test_final_forecast_removal_fails_closed_on_external_dependencies[CREATE TRIGGER external_forecast_input_insert_trigger AFTER INSERT ON external_trigger_host BEGIN INSERT INTO forecast_input_refs DEFAULT VALUES; END-FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER] - sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) near "DEFAULT": syntax error
2 failed, 14 passed in 2.95s