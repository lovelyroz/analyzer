_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B2E0E060>
cursor = <sqlite3.Cursor object at 0x000002C2B1FC1E40>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2D3FFB0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
______________ ERROR at setup of test_correction_appends_a_report_version_and_pit_uses_publication_time _______________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2AEBC0B60>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1D03740>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1BE2150>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B1BE2C60>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1D03740>
cursor = <sqlite3.Cursor object at 0x000002C2B2DC22C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1BE2150>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_correction_appends_a_repo0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1D03740>
cursor = <sqlite3.Cursor object at 0x000002C2B2DC22C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1BE2150>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
__________ ERROR at setup of test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement __________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B1E2CE60>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1E2E900>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1F5F590>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B1BE1310>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1E2E900>
cursor = <sqlite3.Cursor object at 0x000002C2B1C1EB40>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1F5F590>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_pit_quality_order_prefers0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1E2E900>
cursor = <sqlite3.Cursor object at 0x000002C2B1C1EB40>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1F5F590>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
____________________ ERROR at setup of test_canonical_query_fails_closed_on_unresolved_version_tie ____________________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B1C5F5C0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1C5F500>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2E09040>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B2E09580>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1C5F500>
cursor = <sqlite3.Cursor object at 0x000002C2B43643C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2E09040>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_canonical_query_fails_clo0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1C5F500>
cursor = <sqlite3.Cursor object at 0x000002C2B43643C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2E09040>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_______________ ERROR at setup of test_generate_forecast_runs_real_canonical_query_adapter_and_service ________________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B2E138C0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B2E126C0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2491970>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B2491670>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B2E126C0>
cursor = <sqlite3.Cursor object at 0x000002C2B226BA40>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2491970>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_generate_forecast_runs_re0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B2E126C0>
cursor = <sqlite3.Cursor object at 0x000002C2B226BA40>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2491970>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
__________________ ERROR at setup of test_canonical_read_query_supports_explicit_report_type_filter ___________________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B2498DD0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B249A060>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2443080>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B2442510>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B249A060>
cursor = <sqlite3.Cursor object at 0x000002C2B25E6B40>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2443080>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_canonical_read_query_supp0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B249A060>
cursor = <sqlite3.Cursor object at 0x000002C2B25E6B40>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2443080>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_____________ ERROR at setup of test_stage5_loader_requires_approved_company_calendar_and_metric_bindings _____________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B24491F0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B244B740>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B24EED80>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B24EEA50>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B244B740>
cursor = <sqlite3.Cursor object at 0x000002C2B22699C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B24EED80>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_stage5_loader_requires_ap0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B244B740>
cursor = <sqlite3.Cursor object at 0x000002C2B22699C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B24EED80>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_____________________ ERROR at setup of test_invalid_fact_rolls_back_entire_report_version_batch ______________________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B4599FA0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B459B4A0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B45AA540>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B45A9F40>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B459B4A0>
cursor = <sqlite3.Cursor object at 0x000002C2B24448C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B45AA540>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_invalid_fact_rolls_back_e0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B459B4A0>
cursor = <sqlite3.Cursor object at 0x000002C2B24448C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B45AA540>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_______ ERROR at setup of test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass ________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B24EDB80>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B24EDC10>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2443200>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B24430B0>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B24EDC10>
cursor = <sqlite3.Cursor object at 0x000002C2B1A2BDC0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2443200>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_database_fact_identity_an0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B24EDC10>
cursor = <sqlite3.Cursor object at 0x000002C2B1A2BDC0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2443200>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
____________________ ERROR at setup of test_writer_scales_only_monetary_metrics_and_records_policy ____________________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B2492630>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B2441D00>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2E10BF0>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B2E13A40>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B2441D00>
cursor = <sqlite3.Cursor object at 0x000002C2B1BB41C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2E10BF0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_writer_scales_only_moneta0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B2441D00>
cursor = <sqlite3.Cursor object at 0x000002C2B1BB41C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2E10BF0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
______________ ERROR at setup of test_writer_rejects_unknown_metric_value_type_and_scaled_int64_overflow ______________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B2E121B0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B2E11BE0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1F5F590>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B1C5F320>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B2E11BE0>
cursor = <sqlite3.Cursor object at 0x000002C2B2446FC0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1F5F590>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_writer_rejects_unknown_me0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B2E11BE0>
cursor = <sqlite3.Cursor object at 0x000002C2B2446FC0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1F5F590>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_______________ ERROR at setup of test_database_rejects_conversion_policy_inconsistent_with_metric_type _______________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B1E62720>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1E62B40>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1E3BE00>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B1E3A030>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1E62B40>
cursor = <sqlite3.Cursor object at 0x000002C2B2258140>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1E3BE00>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_database_rejects_conversi0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1E62B40>
cursor = <sqlite3.Cursor object at 0x000002C2B2258140>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B1E3BE00>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
____________________ ERROR at setup of test_writer_rounds_after_million_rial_scaling_with_half_up _____________________

self = <sqlalchemy.engine.base.Connection object at 0x000002C2B1BE3AD0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1E2DBB0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2D4FCB0>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002C2B2D4D910>
parameters = [(1, 1000, 1404, 1, 1, 'test-fixture', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1E2DBB0>
cursor = <sqlite3.Cursor object at 0x000002C2B31B6D40>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2D4FCB0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-268/test_writer_rounds_after_milli0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        assert MigrationRunner(engine).upgrade() == 26
        factory = sessionmaker(bind=engine, expire_on_commit=False)
        with factory.begin() as session:
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                              codal_symbol="company-1")
            session.add(company)
            session.flush()
            session.add(CompanySoftwareLifecycle(
                company_id=company.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            session.add(CanonicalShareObservation(
                company_id=company.company_id, shares_outstanding=1000,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_by="test-fixture",
                change_reason="initial test baseline",
            ))
            fiscal_approval = CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-1:1",
                approval_ref="approval-fiscal-start-1", is_active=True,
                scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            )
            session.add(fiscal_approval)
>           session.flush()

src\tests\test_canonical_writer.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002C2B1E2DBB0>
cursor = <sqlite3.Cursor object at 0x000002C2B31B6D40>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon... change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at'
parameters = (1, 1000, 1404, 1, 1, 'test-fixture', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002C2B2D4FCB0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING share_observation_id, recorded_at]
E       [parameters: (1, 1000, 1404, 1, 1, 'test-fixture', 'initial test baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
=============================================== short test summary info ===============================================
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_company_without_initial_share_baseline - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_migration_ten_is_repeatable_and_preserves_supported_legacy_rows - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_migration_nine_enforces_unique_company_symbols_but_allows_missing_codal_symbol - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_shared_bank_template_approval_trigger_uses_industry_scope - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_same_shared_bank_template_version_resolves_for_two_banks - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_writer_keeps_company_identity_while_reusing_one_bank_template_version - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_impossible_jalali_date_without_partial_rows - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_rejects_start_outside_company_fiscal_month - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_rejects_period_crossing_company_fiscal_year - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_fails_closed_without_company_fiscal_calendar - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_periodic_financial_ytd_still_requires_three_six_nine_or_twelve_months - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_standalone_duration_for_bank_periodic_report - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_writer_accepts_explicit_non_calendar_fiscal_start_and_ytd_period - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_writer_persists_only_approved_blank_zero_fallback_as_fallback - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_identical_version_replay_is_duplicate_and_changed_payload_conflicts - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_correction_appends_a_report_version_and_pit_uses_publication_time - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_canonical_query_fails_closed_on_unresolved_version_tie - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_generate_forecast_runs_real_canonical_query_adapter_and_service - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_canonical_read_query_supports_explicit_report_type_filter - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_stage5_loader_requires_approved_company_calendar_and_metric_bindings - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_invalid_fact_rolls_back_entire_report_version_batch - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_writer_scales_only_monetary_metrics_and_records_policy - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_unknown_metric_value_type_and_scaled_int64_overflow - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_database_rejects_conversion_policy_inconsistent_with_metric_type - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
ERROR src/tests/test_canonical_writer.py::test_writer_rounds_after_million_rial_scaling_with_half_up - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
50 passed, 32 errors in 28.66s