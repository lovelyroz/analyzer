(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -x --basetemp .pytest_wave_w1_diag -k "duration-basis or zero-fallback-value or duration-control or zero-fallback-control" src\tests\test_schema_integrity_parity.py
=============================================== test session starts ================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 49 items / 35 deselected / 14 selected

src\tests\test_schema_integrity_parity.py ..E

====================================================== ERRORS ======================================================
_____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-duration-basis] _____

self = <sqlalchemy.engine.base.Connection object at 0x000002359BEA7140>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000235A0134D70>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000235A01B0950>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x00000235A01B12E0>
parameters = [(1, 'F02_TEST_1', 'F02 test 1')]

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
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000235A0134D70>
cursor = <sqlite3.Cursor object at 0x000002359EE8D840>
statement = "INSERT INTO financial_metrics (metric_id,metric_code,metric_name,category,value_type,flow_or_stock,sign_convention) VALUES (?,?,?,'TEST','CURRENCY_IRR','FLOW','NATURAL')"
parameters = (1, 'F02_TEST_1', 'F02 test 1')
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000235A01B0950>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: NOT NULL constraint failed: financial_metrics.is_derived

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-duration-basis]>>
tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w1_diag/test_f02_null_variants_are_rej0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000235A01343E0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 19
        else:
            _upgrade_historical_v9_for_f02(engine, monkeypatch)

        # Migration 16 validates every canonical fact against its FinancialMetric.
        # Seed the metric identities required by the direct-SQL test rows on all
        # three schema lineages (metadata, clean install, and historical-v9).
        with engine.begin() as connection:
            for metric_id in range(1, 5):
>               connection.execute(text(
                    "INSERT INTO financial_metrics "
                    "(metric_id,metric_code,metric_name,category,value_type,flow_or_stock,sign_convention) "
                    "VALUES (:id,:code,:name,'TEST','CURRENCY_IRR','FLOW','NATURAL')"
                ), {
                    "id": metric_id,
                    "code": f"F02_TEST_{metric_id}",
                    "name": f"F02 test {metric_id}",
                })

src\tests\test_schema_integrity_parity.py:318:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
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
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000235A0134D70>
cursor = <sqlite3.Cursor object at 0x000002359EE8D840>
statement = "INSERT INTO financial_metrics (metric_id,metric_code,metric_name,category,value_type,flow_or_stock,sign_convention) VALUES (?,?,?,'TEST','CURRENCY_IRR','FLOW','NATURAL')"
parameters = (1, 'F02_TEST_1', 'F02 test 1')
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000235A01B0950>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: financial_metrics.is_derived
E       [SQL: INSERT INTO financial_metrics (metric_id,metric_code,metric_name,category,value_type,flow_or_stock,sign_convention) VALUES (?,?,?,'TEST','CURRENCY_IRR','FLOW','NATURAL')]
E       [parameters: (1, 'F02_TEST_1', 'F02 test 1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
============================================= short test summary info ==============================================
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-duration-basis] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: financial_metrics.is_derived
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
==================================== 2 passed, 35 deselected, 1 error in 14.62s =