(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src/tests/test_migration_12_constraints.py -q
............................F...                                                                                 [100%]
====================================================== FAILURES =======================================================
_ test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] _

self = <sqlalchemy.engine.base.Connection object at 0x0000014F83B5DA00>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000014F83B50560>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000014F83B5F140>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x0000014F83B5F110>, parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000014F83B50560>
cursor = <sqlite3.Cursor object at 0x0000014F83AB2EC0>
statement = 'INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000014F83B5F140>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-159\test_direct_sql_insert_and_upd3\migration12.sqlite)
table = 'canonical_share_observations'
insert_sql = 'INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)'
update_sql = 'UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1'

    @pytest.mark.parametrize("table,insert_sql,update_sql", [
        ("market_daily",
         "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)",
         "UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE company_id=501"),
        ("fx_rates",
         "INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) VALUES (1404,1,1,'USD','IRR',1,'FREE_MARKET')",
         "UPDATE fx_rates SET jalali_month=7,jalali_day=31 WHERE fx_rate_id=1"),
        ("canonical_financial_periods",
         "INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)",
         "UPDATE canonical_financial_periods SET start_month=7,start_day=31,end_month=7,end_day=31 WHERE period_id=1"),
        ("canonical_share_observations",
         "INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)",
         "UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1"),
        ("company_software_lifecycle",
         "INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)",
         "UPDATE company_software_lifecycle SET software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504"),
    ])
    def test_direct_sql_insert_and_update_guards_cover_each_jalali_table(
        migrated_db, table, insert_sql, update_sql,
    ):
        with migrated_db.begin() as connection:
>           connection.execute(text(insert_sql))

src\tests\test_migration_12_constraints.py:189:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000014F83B50560>
cursor = <sqlite3.Cursor object at 0x0000014F83AB2EC0>
statement = 'INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000014F83B5F140>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
=============================================== short test summary info ===============================================
FAILED src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
1 failed, 31 passed in 10.38s