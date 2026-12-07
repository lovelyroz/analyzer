.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E23EDE0>
cursor = <sqlite3.Cursor object at 0x000001B31E2205C0>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (140312, 1403, 12, 30)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31E27C9E0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_migration12_accepts_real_4\migration12.sqlite)
year = 1403, month = 12, day = 30

    @pytest.mark.parametrize("year,month,day", [
        (1404, 1, 31), (1404, 6, 31), (1404, 7, 30), (1404, 11, 30),
        (1403, 12, 30), (1404, 12, 29), (1405, 12, 29),
        (1406, 12, 29), (1407, 12, 29), (9377, 12, 30),
    ])
    def test_migration12_accepts_real_jalali_dates(migrated_db, year, month, day):
        with migrated_db.begin() as connection:
>           connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (:id,:year,:month,:day)"
            ), {"id": year * 100 + month, "year": year, "month": month, "day": day})

src\tests\test_migration_12_constraints.py:108:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E23EDE0>
cursor = <sqlite3.Cursor object at 0x000001B31E2205C0>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (140312, 1403, 12, 30)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31E27C9E0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)]
E       [parameters: (140312, 1403, 12, 30)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
______________________________ test_migration12_accepts_real_jalali_dates[1404-12-29] ______________________________

self = <sqlalchemy.engine.base.Connection object at 0x000001B31C194830>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D3ABDD0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D7915E0>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001B31D44C7A0>
parameters = [(140412, 1404, 12, 29)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D3ABDD0>
cursor = <sqlite3.Cursor object at 0x000001B31E2210C0>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (140412, 1404, 12, 29)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D7915E0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_migration12_accepts_real_5\migration12.sqlite)
year = 1404, month = 12, day = 29

    @pytest.mark.parametrize("year,month,day", [
        (1404, 1, 31), (1404, 6, 31), (1404, 7, 30), (1404, 11, 30),
        (1403, 12, 30), (1404, 12, 29), (1405, 12, 29),
        (1406, 12, 29), (1407, 12, 29), (9377, 12, 30),
    ])
    def test_migration12_accepts_real_jalali_dates(migrated_db, year, month, day):
        with migrated_db.begin() as connection:
>           connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (:id,:year,:month,:day)"
            ), {"id": year * 100 + month, "year": year, "month": month, "day": day})

src\tests\test_migration_12_constraints.py:108:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D3ABDD0>
cursor = <sqlite3.Cursor object at 0x000001B31E2210C0>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (140412, 1404, 12, 29)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D7915E0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)]
E       [parameters: (140412, 1404, 12, 29)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
______________________________ test_migration12_accepts_real_jalali_dates[1405-12-29] ______________________________

self = <sqlalchemy.engine.base.Connection object at 0x000001B31D791910>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D790F80>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31BD81610>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001B31D793B60>
parameters = [(140512, 1405, 12, 29)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D790F80>
cursor = <sqlite3.Cursor object at 0x000001B31EDA0540>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (140512, 1405, 12, 29)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31BD81610>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_migration12_accepts_real_6\migration12.sqlite)
year = 1405, month = 12, day = 29

    @pytest.mark.parametrize("year,month,day", [
        (1404, 1, 31), (1404, 6, 31), (1404, 7, 30), (1404, 11, 30),
        (1403, 12, 30), (1404, 12, 29), (1405, 12, 29),
        (1406, 12, 29), (1407, 12, 29), (9377, 12, 30),
    ])
    def test_migration12_accepts_real_jalali_dates(migrated_db, year, month, day):
        with migrated_db.begin() as connection:
>           connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (:id,:year,:month,:day)"
            ), {"id": year * 100 + month, "year": year, "month": month, "day": day})

src\tests\test_migration_12_constraints.py:108:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D790F80>
cursor = <sqlite3.Cursor object at 0x000001B31EDA0540>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (140512, 1405, 12, 29)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31BD81610>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)]
E       [parameters: (140512, 1405, 12, 29)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
______________________________ test_migration12_accepts_real_jalali_dates[1406-12-29] ______________________________

self = <sqlalchemy.engine.base.Connection object at 0x000001B31BD83620>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31BDA0CB0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D363860>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001B31D363B90>
parameters = [(140612, 1406, 12, 29)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31BDA0CB0>
cursor = <sqlite3.Cursor object at 0x000001B31E26A540>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (140612, 1406, 12, 29)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D363860>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_migration12_accepts_real_7\migration12.sqlite)
year = 1406, month = 12, day = 29

    @pytest.mark.parametrize("year,month,day", [
        (1404, 1, 31), (1404, 6, 31), (1404, 7, 30), (1404, 11, 30),
        (1403, 12, 30), (1404, 12, 29), (1405, 12, 29),
        (1406, 12, 29), (1407, 12, 29), (9377, 12, 30),
    ])
    def test_migration12_accepts_real_jalali_dates(migrated_db, year, month, day):
        with migrated_db.begin() as connection:
>           connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (:id,:year,:month,:day)"
            ), {"id": year * 100 + month, "year": year, "month": month, "day": day})

src\tests\test_migration_12_constraints.py:108:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31BDA0CB0>
cursor = <sqlite3.Cursor object at 0x000001B31E26A540>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (140612, 1406, 12, 29)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D363860>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)]
E       [parameters: (140612, 1406, 12, 29)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
______________________________ test_migration12_accepts_real_jalali_dates[1407-12-29] ______________________________

self = <sqlalchemy.engine.base.Connection object at 0x000001B31D79AFF0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31DFF2BA0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D1EFA10>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001B31D7AFA40>
parameters = [(140712, 1407, 12, 29)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31DFF2BA0>
cursor = <sqlite3.Cursor object at 0x000001B31E5EE8C0>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (140712, 1407, 12, 29)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D1EFA10>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_migration12_accepts_real_8\migration12.sqlite)
year = 1407, month = 12, day = 29

    @pytest.mark.parametrize("year,month,day", [
        (1404, 1, 31), (1404, 6, 31), (1404, 7, 30), (1404, 11, 30),
        (1403, 12, 30), (1404, 12, 29), (1405, 12, 29),
        (1406, 12, 29), (1407, 12, 29), (9377, 12, 30),
    ])
    def test_migration12_accepts_real_jalali_dates(migrated_db, year, month, day):
        with migrated_db.begin() as connection:
>           connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (:id,:year,:month,:day)"
            ), {"id": year * 100 + month, "year": year, "month": month, "day": day})

src\tests\test_migration_12_constraints.py:108:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31DFF2BA0>
cursor = <sqlite3.Cursor object at 0x000001B31E5EE8C0>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (140712, 1407, 12, 29)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D1EFA10>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)]
E       [parameters: (140712, 1407, 12, 29)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
______________________________ test_migration12_accepts_real_jalali_dates[9377-12-30] ______________________________

self = <sqlalchemy.engine.base.Connection object at 0x000001B31E8885C0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E7DC6E0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31DB97950>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001B31E8885F0>
parameters = [(937712, 9377, 12, 30)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E7DC6E0>
cursor = <sqlite3.Cursor object at 0x000001B31D649740>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (937712, 9377, 12, 30)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31DB97950>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_migration12_accepts_real_9\migration12.sqlite)
year = 9377, month = 12, day = 30

    @pytest.mark.parametrize("year,month,day", [
        (1404, 1, 31), (1404, 6, 31), (1404, 7, 30), (1404, 11, 30),
        (1403, 12, 30), (1404, 12, 29), (1405, 12, 29),
        (1406, 12, 29), (1407, 12, 29), (9377, 12, 30),
    ])
    def test_migration12_accepts_real_jalali_dates(migrated_db, year, month, day):
        with migrated_db.begin() as connection:
>           connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (:id,:year,:month,:day)"
            ), {"id": year * 100 + month, "year": year, "month": month, "day": day})

src\tests\test_migration_12_constraints.py:108:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E7DC6E0>
cursor = <sqlite3.Cursor object at 0x000001B31D649740>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)'
parameters = (937712, 9377, 12, 30)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31DB97950>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (?,?,?,?)]
E       [parameters: (937712, 9377, 12, 30)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_____________________ test_jdatetime_leap_year_rule_matches_sqlite_for_entire_supported_range ______________________

self = <sqlalchemy.engine.base.Connection object at 0x000001B31D303110>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E7DC320>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D4F3890>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001B31DAB4C50>, parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E7DC320>
cursor = <sqlite3.Cursor object at 0x000001B31D64AAC0>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (30001,9377,12,30)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D4F3890>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_jdatetime_leap_year_rule_0\migration12.sqlite)

    def test_jdatetime_leap_year_rule_matches_sqlite_for_entire_supported_range(migrated_db):
        import jdatetime

        # Compare the actual Migration 12 SQLite predicate with jdatetime for every
        # supported year, rather than duplicating the calendar rule in this test.
        year_expression = migration_runner._sqlite_jalali_date_valid(
            ":year", "12", "30"
        )
        with migrated_db.connect() as connection:
            for year in range(1, 9378):
                accepted_by_library = True
                try:
                    jdatetime.date(year, 12, 30)
                except ValueError:
                    accepted_by_library = False

                accepted_by_sqlite = bool(connection.execute(
                    text(f"SELECT {year_expression}"),
                    {"year": year},
                ).scalar_one())

                assert accepted_by_sqlite == accepted_by_library, (
                    f"Jalali leap-year mismatch for {year}: "
                    f"jdatetime={accepted_by_library}, SQLite={accepted_by_sqlite}"
                )

        # Explicitly prove the supported upper boundary and reject values outside it.
        with migrated_db.begin() as connection:
>           connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (30001,9377,12,30)"
            ))

src\tests\test_migration_12_constraints.py:156:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E7DC320>
cursor = <sqlite3.Cursor object at 0x000001B31D64AAC0>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (30001,9377,12,30)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D4F3890>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (30001,9377,12,30)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_ test_direct_sql_insert_and_update_guards_cover_each_jalali_table[market_daily-INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)-UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE company_id=501] _

self = <sqlalchemy.engine.base.Connection object at 0x000001B31D628B00>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D61AA50>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D62A6F0>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001B31D62B560>, parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D61AA50>
cursor = <sqlite3.Cursor object at 0x000001B31E1BED40>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D62A6F0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_direct_sql_insert_and_upd0\migration12.sqlite)
table = 'market_daily'
insert_sql = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)'
update_sql = 'UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE company_id=501'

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
            # Share observations are valid only on/after the company's recorded
            # software-use start date. Seed that prerequisite before testing the
            # independent Jalali INSERT/UPDATE guards.
            if table == "canonical_share_observations":
                connection.execute(text(
                    "INSERT INTO company_software_lifecycle "
                    "(company_id,software_use_start_jalali_year,"
                    "software_use_start_jalali_month,software_use_start_jalali_day) "
                    "VALUES (503,1403,1,1)"
                ))
>           connection.execute(text(insert_sql))

src\tests\test_migration_12_constraints.py:199:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D61AA50>
cursor = <sqlite3.Cursor object at 0x000001B31E1BED40>
statement = 'INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D62A6F0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_ test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_financial_periods-INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)-UPDATE canonical_financial_periods SET start_month=7,start_day=31,end_month=7,end_day=31 WHERE period_id=1] _

self = <sqlalchemy.engine.base.Connection object at 0x000001B31E68E750>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E68C200>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31E68C800>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001B31E68FFB0>, parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E68C200>
cursor = <sqlite3.Cursor object at 0x000001B31D1E2DC0>
statement = "INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31E68C800>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_direct_sql_insert_and_upd2\migration12.sqlite)
table = 'canonical_financial_periods'
insert_sql = "INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)"
update_sql = 'UPDATE canonical_financial_periods SET start_month=7,start_day=31,end_month=7,end_day=31 WHERE period_id=1'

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
            # Share observations are valid only on/after the company's recorded
            # software-use start date. Seed that prerequisite before testing the
            # independent Jalali INSERT/UPDATE guards.
            if table == "canonical_share_observations":
                connection.execute(text(
                    "INSERT INTO company_software_lifecycle "
                    "(company_id,software_use_start_jalali_year,"
                    "software_use_start_jalali_month,software_use_start_jalali_day) "
                    "VALUES (503,1403,1,1)"
                ))
>           connection.execute(text(insert_sql))

src\tests\test_migration_12_constraints.py:199:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31E68C200>
cursor = <sqlite3.Cursor object at 0x000001B31D1E2DC0>
statement = "INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31E68C800>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_ test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] _

self = <sqlalchemy.engine.base.Connection object at 0x000001B31E68DDF0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D628290>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31E68E6C0>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001B31E68D4C0>, parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D628290>
cursor = <sqlite3.Cursor object at 0x000001B31E5B8FC0>
statement = 'INSERT INTO company_software_lifecycle (company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (503,1403,1,1)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31E68E6C0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_direct_sql_insert_and_upd3\migration12.sqlite)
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
            # Share observations are valid only on/after the company's recorded
            # software-use start date. Seed that prerequisite before testing the
            # independent Jalali INSERT/UPDATE guards.
            if table == "canonical_share_observations":
>               connection.execute(text(
                    "INSERT INTO company_software_lifecycle "
                    "(company_id,software_use_start_jalali_year,"
                    "software_use_start_jalali_month,software_use_start_jalali_day) "
                    "VALUES (503,1403,1,1)"
                ))

src\tests\test_migration_12_constraints.py:193:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D628290>
cursor = <sqlite3.Cursor object at 0x000001B31E5B8FC0>
statement = 'INSERT INTO company_software_lifecycle (company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (503,1403,1,1)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31E68E6C0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO company_software_lifecycle (company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (503,1403,1,1)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_ test_direct_sql_insert_and_update_guards_cover_each_jalali_table[company_software_lifecycle-INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)-UPDATE company_software_lifecycle SET software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504] _

self = <sqlalchemy.engine.base.Connection object at 0x000001B31D2398E0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D2391C0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D239340>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001B31D23B9B0>, parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D2391C0>
cursor = <sqlite3.Cursor object at 0x000001B31EB583C0>
statement = 'INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D239340>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: FOREIGN KEY constraint failed

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_direct_sql_insert_and_upd4\migration12.sqlite)
table = 'company_software_lifecycle'
insert_sql = 'INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)'
update_sql = 'UPDATE company_software_lifecycle SET software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504'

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
            # Share observations are valid only on/after the company's recorded
            # software-use start date. Seed that prerequisite before testing the
            # independent Jalali INSERT/UPDATE guards.
            if table == "canonical_share_observations":
                connection.execute(text(
                    "INSERT INTO company_software_lifecycle "
                    "(company_id,software_use_start_jalali_year,"
                    "software_use_start_jalali_month,software_use_start_jalali_day) "
                    "VALUES (503,1403,1,1)"
                ))
>           connection.execute(text(insert_sql))

src\tests\test_migration_12_constraints.py:199:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001B31D2391C0>
cursor = <sqlite3.Cursor object at 0x000001B31EB583C0>
statement = 'INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001B31D239340>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
E       [SQL: INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
________________________ test_migration12_is_idempotent_and_preserves_prior_rows_and_schema ________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-187/test_migration12_is_idempotent0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001B31E60B050>

    def test_migration12_is_idempotent_and_preserves_prior_rows_and_schema(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'preservation.sqlite'}")
        migrations = _migration_prefix(monkeypatch, 11)
        assert MigrationRunner(engine).upgrade() == 11
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (601,1404,1,1)"
            ))
            before_objects = dict(connection.execute(text(
                "SELECT type || ':' || name, sql FROM sqlite_master "
                "WHERE sql IS NOT NULL AND name NOT LIKE 'sqlite_%'"
            )).all())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 17
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_migration_12_constraints.py:230:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_migration12_is_idempotent0\preservation.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}')))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
            # Check referential integrity before committing the rebuild so a
            # failed check rolls the entire DDL/data-copy transaction back.
            violations = cursor.execute("PRAGMA foreign_key_check").fetchall()
            if violations:
>               raise RuntimeError("TEMPLATE_SCOPE_FOREIGN_KEY_CHECK_FAILED")
E               RuntimeError: TEMPLATE_SCOPE_FOREIGN_KEY_CHECK_FAILED

src\migrations\runner.py:880: RuntimeError
___________________ test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent ___________________

    def test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)

>       assert runner.upgrade() == 13
E       assert 17 == 13
E        +  where 17 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001B31E821370>.upgrade

src\tests\test_stage1_database_integrity.py:34: AssertionError
_____________________ test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows ______________________

    def test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows():
        engine = create_engine("sqlite:///:memory:")
        Base.metadata.create_all(bind=engine)
        LegacyForecastBase.metadata.create_all(bind=engine)
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)"))
            for version in range(1, 8):
                connection.execute(text("INSERT INTO schema_migrations (version, name, applied_at) VALUES (:v, :n, '2024-01-01')"), {"v": version, "n": f"migration_{version}"})
            connection.execute(text("INSERT INTO raw_financial_facts (company_id, report_version_id, period_id, raw_item_name) VALUES (1, 1, 1, 'preserve-me')"))
            connection.execute(text("INSERT INTO normalized_financial_facts (company_id, period_id, metric_id, raw_fact_id, value_irr, source_report_version_id, quality_status) VALUES (1, 1, 1, 1, 123, 1, 'VALID')"))
            connection.execute(text("INSERT INTO reports (company_id, report_type, title, financial_period_id, is_correction) VALUES (1, 'QUARTERLY', 'preserve-report', 1, 0)"))
            connection.execute(text("INSERT INTO report_versions (report_id, version_number, publication_datetime, is_current_version, is_restated) VALUES (1, 1, '2024-01-01', 1, 0)"))
            connection.execute(text("INSERT INTO share_count_history (company_id, effective_date, shares_outstanding, capital, source) VALUES (1, '2024-01-01', 1000, 1000, 'preserve-share')"))
            connection.execute(text("INSERT INTO corporate_actions (company_id, effective_date, action_type, source) VALUES (1, '2024-02-01', 'SPLIT', 'preserve-action')"))
            connection.execute(text("INSERT INTO forecast_versions (company_id, forecast_period_id, forecast_horizon, scenario, version_number, forecast_timestamp, data_cutoff_datetime, model_version, forecast_method, data_quality, baseline_method, industry_code) VALUES (1, 1, '12M', 'BASE', 1, '2024-01-01', '2023-12-31', 'V1', 'test', 'OK', 'test', 'T')"))
            forecast_id = connection.execute(text("SELECT forecast_version_id FROM forecast_versions")).scalar_one()
            connection.execute(text("INSERT INTO forecast_input_refs (forecast_version_id, fact_key) VALUES (:id, 'REV')"), {"id": forecast_id})

        runner = MigrationRunner(engine)
>       assert runner.upgrade() == 13
               ^^^^^^^^^^^^^^^^

src\tests\test_stage1_database_integrity.py:78:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///:memory:)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}')))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
            # Check referential integrity before committing the rebuild so a
            # failed check rolls the entire DDL/data-copy transaction back.
            violations = cursor.execute("PRAGMA foreign_key_check").fetchall()
            if violations:
>               raise RuntimeError("TEMPLATE_SCOPE_FOREIGN_KEY_CHECK_FAILED")
E               RuntimeError: TEMPLATE_SCOPE_FOREIGN_KEY_CHECK_FAILED

src\migrations\runner.py:880: RuntimeError
_________________________ test_migration_runner_upgrades_empty_database_and_is_idempotent __________________________

    def test_migration_runner_upgrades_empty_database_and_is_idempotent():
        migration_engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(migration_engine)
        assert runner.current_version() == 0
>       assert runner.upgrade() == 13
E       assert 17 == 13
E        +  where 17 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001B31D1ECCE0>.upgrade

src\tests\test_stage1_rules.py:262: AssertionError
______________________ test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-187/test_runner_empty_upgrade_repe0')

    def test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries(tmp_path):
        empty_engine = create_engine(f"sqlite:///{tmp_path / 'empty.sqlite'}")
        runner = MigrationRunner(empty_engine)
>       assert runner.upgrade() == runner.upgrade() == 13
E       assert 17 == 13
E        +  where 17 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001B31E1889E0>.upgrade

src\tests\test_task017_model_constraints.py:213: AssertionError
________________________ test_runner_recognizes_legacy_baseline_without_losing_business_row ________________________

db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_runner_recognizes_legacy_0\constraints.sqlite)

    def test_runner_recognizes_legacy_baseline_without_losing_business_row(db):
        with db.begin() as c:
            c.execute(text("CREATE TABLE legacy_business (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
            c.execute(text("INSERT INTO legacy_business VALUES (1, 'keep')"))
>       assert MigrationRunner(db).upgrade() == 13
E       assert 17 == 13
E        +  where 17 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001B31EC45DF0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001B31EC45DF0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_runner_recognizes_legacy_0\constraints.sqlite))

src\tests\test_task017_model_constraints.py:224: AssertionError
__________________ test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk __________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-187/test_shared_bank_scope_migrati0')

    def test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope.sqlite'}")
        assert MigrationRunner(engine).upgrade() == 17
        with engine.connect() as connection:
            connection.exec_driver_sql("PRAGMA foreign_keys=OFF")
            connection.commit()
            connection.exec_driver_sql("BEGIN IMMEDIATE")
            connection.exec_driver_sql(
                "INSERT INTO industries(industry_code,industry_name) VALUES ('BANK','Bank')"
            )
            connection.exec_driver_sql(
                "INSERT INTO companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
                "VALUES ('LEGACY','Legacy Bank',1,'legacy-bank','ACTIVE',1)"
            )
            connection.exec_driver_sql("DROP TABLE company_table_template")
            connection.exec_driver_sql(
                "CREATE TABLE company_table_template ("
                "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                "company_id INTEGER NOT NULL, report_type_id VARCHAR(40) NOT NULL, "
                "created_at DATETIME NOT NULL, created_by VARCHAR(200) NOT NULL, "
                "CONSTRAINT uq_company_template_report_type UNIQUE(company_id,report_type_id), "
                "CONSTRAINT chk_template_id_nonempty CHECK(length(trim(template_id))>0), "
                "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
            )
            connection.exec_driver_sql(
                "INSERT INTO company_table_template VALUES "
                "('legacy-company-template',1,'PERIODIC_FINANCIAL','2026-01-01 00:00:00','legacy-test')"
            )
            connection.exec_driver_sql(
                "INSERT INTO company_table_template_version "
                "(template_id,version_number,version_label,status,source_workbook_sha256,template_sha256,"
                "template_schema_version,created_at,created_by) "
                "VALUES ('legacy-company-template',1,'1','DRAFT',:source,:template,1,"
                "'2026-01-01 00:00:00','legacy-test')",
                {"source": "a" * 64, "template": "b" * 64},
            )
            connection.commit()
            connection.exec_driver_sql("PRAGMA foreign_keys=ON")
            connection.commit()

>       migration_runner._apply_shared_bank_template_scope(engine)

src\tests\test_template_catalog_repository.py:176:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-187\test_shared_bank_scope_migrati0\legacy_template_scope.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
>               cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )
E               sqlite3.OperationalError: error in trigger trg_template_version_approval_guard: no such table: main.company_table_template

src\migrations\runner.py:818: OperationalError
______________________________ test_non_bank_industry_cannot_create_a_shared_template ______________________________

catalog_session = (<sqlalchemy.orm.session.Session object at 0x000001B31E1AF170>, 1)

    def test_non_bank_industry_cannot_create_a_shared_template(catalog_session):
        session, _company_id = catalog_session
        with session.begin_nested():
            definition = _definition("1")
>           with pytest.raises(ValueError, match="TEMPLATE_SCOPE_INVALID"):
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           AssertionError: Regex pattern did not match.
E             Expected regex: 'TEMPLATE_SCOPE_INVALID'
E             Actual message: 'TEMPLATE_DRAFT_DEFINITION_MISMATCH'

src\tests\test_template_catalog_repository.py:233: AssertionError
______________________ test_cross_node_spans_from_different_template_versions_do_not_conflict ______________________

self = <src.ingestion.excel.template_lifecycle.TemplateLifecycleService object at 0x000001B31EFC7920>
template_version_id = 1, actor = 'test-operator', approval_ref = 'approval-v1-cross-node'
company_external_id = 'company-test', industry_code = None

    def approve(self, template_version_id: int, *, actor: str, approval_ref: str,
                company_external_id: str | None = None,
                industry_code: str | None = None) -> None:
        row = self.session.get(CompanyTableTemplateVersion, template_version_id)
        if row is None or row.status != "DRAFT" or not actor.strip():
            raise ValueError("TEMPLATE_APPROVAL_STATE_INVALID")
        from src.models.template_catalog import CompanyTableTemplate
        from src.models.canonical import CanonicalIdentityBinding
        from src.models.entity import Company, Industry
        scope_template = self.session.get(CompanyTableTemplate, row.template_id)
        if scope_template is None:
            raise ValueError("TEMPLATE_SCOPE_INVALID")

        if scope_template.scope_type == "INDUSTRY":
            resolved_industry = scope_template.industry_code
            if industry_code is not None and industry_code != resolved_industry:
                raise ValueError("TEMPLATE_SCOPE_MISMATCH")
            if company_external_id is not None:
                binding = self.session.scalar(select(CanonicalIdentityBinding).where(
                    CanonicalIdentityBinding.identity_kind == "company",
                    CanonicalIdentityBinding.external_identity == company_external_id,
                    CanonicalIdentityBinding.is_active.is_(True)))
                company = self.session.get(Company, binding.internal_id) if binding else None
                industry = self.session.get(Industry, company.industry_id) if company else None
                if industry is None or industry.industry_code != resolved_industry:
                    raise ValueError("TEMPLATE_COMPANY_BINDING_MISSING")
            if resolved_industry != "BANK":
                raise ValueError("TEMPLATE_SCOPE_INVALID")
            industry_row = self.session.scalar(select(Industry).where(
                Industry.industry_code == resolved_industry))
            if industry_row is None:
                raise ValueError("TEMPLATE_INDUSTRY_BINDING_MISSING")
            industry_binding = self.session.scalar(select(CanonicalIdentityBinding).where(
                CanonicalIdentityBinding.identity_kind == "industry",
                CanonicalIdentityBinding.external_identity == resolved_industry,
                CanonicalIdentityBinding.internal_id == industry_row.industry_id,
                CanonicalIdentityBinding.is_active.is_(True)))
            if industry_binding is None:
                raise ValueError("TEMPLATE_INDUSTRY_BINDING_MISSING")
            try:
                resolve_approval(self.session, approval_kind="industry",
                    external_identity=resolved_industry,
                    approval_ref=industry_binding.approval_ref, expected_scope={})
            except ApprovalResolutionError as exc:
                raise ValueError(exc.code) from exc
            scope = {"industry_code": resolved_industry,
                     "report_type_id": scope_template.report_type_id,
                     "template_id": row.template_id, "template_version": row.version_label,
                     "template_sha256": row.template_sha256.lower()}
        elif scope_template.scope_type == "COMPANY":
            binding = self.session.scalar(select(CanonicalIdentityBinding).where(
                CanonicalIdentityBinding.identity_kind == "company",
                CanonicalIdentityBinding.internal_id == scope_template.company_id,
                CanonicalIdentityBinding.external_identity == company_external_id,
                CanonicalIdentityBinding.is_active.is_(True))) if company_external_id else None
            if binding is None or industry_code is not None:
                raise ValueError("TEMPLATE_COMPANY_BINDING_MISSING")
            scope = {"company_id": company_external_id,
                     "report_type_id": scope_template.report_type_id,
                     "template_id": row.template_id, "template_version": row.version_label,
                     "template_sha256": row.template_sha256.lower()}
        else:
            raise ValueError("TEMPLATE_SCOPE_INVALID")

        identity = f"{row.template_id}:{row.version_label}:{row.template_sha256}"
        try:
>           resolve_approval(self.session, approval_kind="template", external_identity=identity,
                             approval_ref=approval_ref, expected_scope=scope)

src\ingestion\excel\template_lifecycle.py:83:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x000001B31ED9AA80>, approval_kind = 'template'
external_identity = 'template-test:1:01c5eaadd457fbe8eac0cba20cf5b82d77aaddcd065ffe12e69ca0b461000f06'
expected_scope = {'industry_code': 'BANK', 'report_type_id': 'PERIODIC_FINANCIAL', 'template_id': 'template-test', 'template_version': '1', ...}
approval_ref = 'approval-v1-cross-node'

    def resolve_approval(
        session: Session,
        *,
        approval_kind: str,
        external_identity: str,
        expected_scope: Mapping[str, str] | None,
        approval_ref: str | None = None,
    ) -> CanonicalApproval:
        """Resolve one active catalog row and reject stale, foreign, or ambiguous approvals."""
        if not approval_kind or not external_identity:
            raise ApprovalResolutionError("APPROVAL_IDENTITY_MISSING")
        scope_json = canonical_scope_json(expected_scope)
        if approval_ref is not None:
            row = session.scalar(select(CanonicalApproval).where(CanonicalApproval.approval_ref == approval_ref))
            if row is None:
                raise ApprovalResolutionError("APPROVAL_MISSING")
            if not row.is_active:
                raise ApprovalResolutionError("APPROVAL_REVOKED")
            if row.approval_kind != approval_kind or row.external_identity != external_identity:
                raise ApprovalResolutionError("APPROVAL_SCOPE_MISMATCH")
            if row.scope_json != scope_json:
>               raise ApprovalResolutionError("APPROVAL_SCOPE_MISMATCH")
E               src.ingestion.approval_catalog.ApprovalResolutionError: APPROVAL_SCOPE_MISMATCH

src\ingestion\approval_catalog.py:47: ApprovalResolutionError

The above exception was the direct cause of the following exception:

catalog_session = (<sqlalchemy.orm.session.Session object at 0x000001B31ED9AA80>, 1)

    def test_cross_node_spans_from_different_template_versions_do_not_conflict(catalog_session):
        session, company_id = catalog_session
        definition = _wide_definition("1")
        with session.begin_nested():
            first = TemplateCatalogRepository(session).create_draft(
                template_id="template-test", company_id=company_id,
                report_type_id="PERIODIC_FINANCIAL", version_label="1",
                source_workbook_sha256=definition.source_workbook_sha256,
                actor="test-operator", definition=definition)
            first_node = session.scalar(select(TemplateLayoutNode).where(
                TemplateLayoutNode.template_version_id == first.template_version_id))
            TemplateCatalogRepository(session).add_extraction_span(node_id=first_node.node_id,
                source_column_index=2, start_row=2, end_row=3, span_order=1)
            first_id = first.template_version_id
            reference = "approval-v1-cross-node"
            identity = f"template-test:1:{definition.template_sha256}"
            scope = {"company_id": "company-test", "report_type_id": "PERIODIC_FINANCIAL",
                "template_id": "template-test", "template_version": "1",
                "template_sha256": definition.template_sha256.lower()}
            session.add(CanonicalApproval(approval_ref=reference, approval_kind="template",
                external_identity=identity, scope_json=json.dumps(scope, sort_keys=True, separators=(",", ":")),
                is_active=True))
            session.flush()
>           TemplateLifecycleService(session).approve(first_id, actor="test-operator",
                approval_ref=reference, company_external_id="company-test")

src\tests\test_template_catalog_repository.py:559:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <src.ingestion.excel.template_lifecycle.TemplateLifecycleService object at 0x000001B31EFC7920>
template_version_id = 1, actor = 'test-operator', approval_ref = 'approval-v1-cross-node'
company_external_id = 'company-test', industry_code = None

    def approve(self, template_version_id: int, *, actor: str, approval_ref: str,
                company_external_id: str | None = None,
                industry_code: str | None = None) -> None:
        row = self.session.get(CompanyTableTemplateVersion, template_version_id)
        if row is None or row.status != "DRAFT" or not actor.strip():
            raise ValueError("TEMPLATE_APPROVAL_STATE_INVALID")
        from src.models.template_catalog import CompanyTableTemplate
        from src.models.canonical import CanonicalIdentityBinding
        from src.models.entity import Company, Industry
        scope_template = self.session.get(CompanyTableTemplate, row.template_id)
        if scope_template is None:
            raise ValueError("TEMPLATE_SCOPE_INVALID")

        if scope_template.scope_type == "INDUSTRY":
            resolved_industry = scope_template.industry_code
            if industry_code is not None and industry_code != resolved_industry:
                raise ValueError("TEMPLATE_SCOPE_MISMATCH")
            if company_external_id is not None:
                binding = self.session.scalar(select(CanonicalIdentityBinding).where(
                    CanonicalIdentityBinding.identity_kind == "company",
                    CanonicalIdentityBinding.external_identity == company_external_id,
                    CanonicalIdentityBinding.is_active.is_(True)))
                company = self.session.get(Company, binding.internal_id) if binding else None
                industry = self.session.get(Industry, company.industry_id) if company else None
                if industry is None or industry.industry_code != resolved_industry:
                    raise ValueError("TEMPLATE_COMPANY_BINDING_MISSING")
            if resolved_industry != "BANK":
                raise ValueError("TEMPLATE_SCOPE_INVALID")
            industry_row = self.session.scalar(select(Industry).where(
                Industry.industry_code == resolved_industry))
            if industry_row is None:
                raise ValueError("TEMPLATE_INDUSTRY_BINDING_MISSING")
            industry_binding = self.session.scalar(select(CanonicalIdentityBinding).where(
                CanonicalIdentityBinding.identity_kind == "industry",
                CanonicalIdentityBinding.external_identity == resolved_industry,
                CanonicalIdentityBinding.internal_id == industry_row.industry_id,
                CanonicalIdentityBinding.is_active.is_(True)))
            if industry_binding is None:
                raise ValueError("TEMPLATE_INDUSTRY_BINDING_MISSING")
            try:
                resolve_approval(self.session, approval_kind="industry",
                    external_identity=resolved_industry,
                    approval_ref=industry_binding.approval_ref, expected_scope={})
            except ApprovalResolutionError as exc:
                raise ValueError(exc.code) from exc
            scope = {"industry_code": resolved_industry,
                     "report_type_id": scope_template.report_type_id,
                     "template_id": row.template_id, "template_version": row.version_label,
                     "template_sha256": row.template_sha256.lower()}
        elif scope_template.scope_type == "COMPANY":
            binding = self.session.scalar(select(CanonicalIdentityBinding).where(
                CanonicalIdentityBinding.identity_kind == "company",
                CanonicalIdentityBinding.internal_id == scope_template.company_id,
                CanonicalIdentityBinding.external_identity == company_external_id,
                CanonicalIdentityBinding.is_active.is_(True))) if company_external_id else None
            if binding is None or industry_code is not None:
                raise ValueError("TEMPLATE_COMPANY_BINDING_MISSING")
            scope = {"company_id": company_external_id,
                     "report_type_id": scope_template.report_type_id,
                     "template_id": row.template_id, "template_version": row.version_label,
                     "template_sha256": row.template_sha256.lower()}
        else:
            raise ValueError("TEMPLATE_SCOPE_INVALID")

        identity = f"{row.template_id}:{row.version_label}:{row.template_sha256}"
        try:
            resolve_approval(self.session, approval_kind="template", external_identity=identity,
                             approval_ref=approval_ref, expected_scope=scope)
        except ApprovalResolutionError as exc:
>           raise ValueError(exc.code) from exc
E           ValueError: APPROVAL_SCOPE_MISMATCH

src\ingestion\excel\template_lifecycle.py:86: ValueError
============================================= short test summary info ==============================================
FAILED src/tests/test_canonical_share_history.py::test_migration_eleven_adds_empty_append_only_canonical_store - assert 17 == 16
FAILED src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_SCOPE_OR_APPROVAL_INVALID
FAILED src/tests/test_canonical_writer.py::test_shared_bank_template_approval_trigger_uses_industry_scope - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: company_table_template_version...
FAILED src/tests/test_canonical_writer.py::test_writer_keeps_company_identity_while_reusing_one_bank_template_version - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_SCOPE_OR_APPROVAL_INVALID
FAILED src/tests/test_canonical_writer.py::test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_writer_accepts_explicit_non_calendar_fiscal_start_and_ytd_period - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_writer_persists_only_approved_blank_zero_fallback_as_fallback - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_identical_version_replay_is_duplicate_and_changed_payload_conflicts - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_correction_appends_a_report_version_and_pit_uses_publication_time - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_canonical_query_fails_closed_on_unresolved_version_tie - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_canonical_read_query_supports_explicit_report_type_filter - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_stage5_loader_requires_approved_company_calendar_and_metric_bindings - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_writer_scales_only_monetary_metrics_and_records_policy - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_writer_rejects_unknown_metric_value_type_and_scaled_int64_overflow - AssertionError: Regex pattern did not match.
FAILED src/tests/test_canonical_writer.py::test_database_rejects_conversion_policy_inconsistent_with_metric_type - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_canonical_writer.py::test_writer_rounds_after_million_rial_scaling_with_half_up - src.ingestion.canonical_writer.CanonicalWriteError: TEMPLATE_VERSION_ID_REQUIRED
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_historical_v9_metadata_lineage_continues_forward_without_losing_columns - assert 18 == 17
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_clean_install_lineage_includes_company_template_catalog - assert 17 == 16
FAILED src/tests/test_migration_12_constraints.py::test_migration12_partial_indexes_enforce_both_source_branches[normalized_fact_id-derived_input_fact_id] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_partial_indexes_enforce_both_source_branches[derived_input_fact_id-normalized_fact_id] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-1-31] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-6-31] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-7-30] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-11-30] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1403-12-30] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-12-29] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1405-12-29] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1406-12-29] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1407-12-29] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[9377-12-30] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_jdatetime_leap_year_rule_matches_sqlite_for_entire_supported_range - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[market_daily-INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)-UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE company_id=501] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_financial_periods-INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)-UPDATE canonical_financial_periods SET start_month=7,start_day=31,end_month=7,end_day=31 WHERE period_id=1] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[company_software_lifecycle-INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)-UPDATE company_software_lifecycle SET software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) FOREIGN KEY constraint failed
FAILED src/tests/test_migration_12_constraints.py::test_migration12_is_idempotent_and_preserves_prior_rows_and_schema - RuntimeError: TEMPLATE_SCOPE_FOREIGN_KEY_CHECK_FAILED
FAILED src/tests/test_stage1_database_integrity.py::test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent - assert 17 == 13
FAILED src/tests/test_stage1_database_integrity.py::test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows - RuntimeError: TEMPLATE_SCOPE_FOREIGN_KEY_CHECK_FAILED
FAILED src/tests/test_stage1_rules.py::test_migration_runner_upgrades_empty_database_and_is_idempotent - assert 17 == 13
FAILED src/tests/test_task017_model_constraints.py::test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries - assert 17 == 13
FAILED src/tests/test_task017_model_constraints.py::test_runner_recognizes_legacy_baseline_without_losing_business_row - assert 17 == 13
FAILED src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk - sqlite3.OperationalError: error in trigger trg_template_version_approval_guard: no such table: main.company_tabl...
FAILED src/tests/test_template_catalog_repository.py::test_non_bank_industry_cannot_create_a_shared_template - AssertionError: Regex pattern did not match.
FAILED src/tests/test_template_catalog_repository.py::test_cross_node_spans_from_different_template_versions_do_not_conflict - ValueError: APPROVAL_SCOPE_MISMATCH
47 failed, 2238 passed in 58.20s