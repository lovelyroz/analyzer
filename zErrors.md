(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w1_diag src\tests\test_schema_integrity_parity.py
..............FF....FF....FF....FF....FF....FF...                                                             [100%]
===================================================== FAILURES =====================================================
______________ test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-duration-basis] ______________

self = <sqlalchemy.engine.base.Connection object at 0x0000017462530590>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174624EF9B0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462516A20>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174624EF9B0>
cursor = <sqlite3.Cursor object at 0x00000174624F6BC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462516A20>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CHECK constraint failed: chk_canonical_fact_scenario

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_null_variants_are_rej1\f02_metadata.sqlite)
case = 'duration-basis', trigger_name = 'trg_f02_duration_basis_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
update_sql = 'UPDATE canonical_financial_facts SET duration_basis=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,'DURATION',NULL,5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize(
        "case,trigger_name,seed_sql,update_sql,insert_sql",
        F02_BEHAVIOR_CASES,
        ids=[case[0] for case in F02_BEHAVIOR_CASES],
    )
    def test_f02_null_variants_are_rejected_on_full_supported_schemas(
        f02_lineage_engine, case, trigger_name, seed_sql, update_sql, insert_sql
    ):
        with f02_lineage_engine.connect() as connection:
            trigger_exists = connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": trigger_name}).first()
        assert trigger_exists is not None
        update_trigger = trigger_name.replace("_insert", "_update")
        with f02_lineage_engine.connect() as connection:
            assert connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": update_trigger}).first() is not None

        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(seed_sql)

src\tests\test_schema_integrity_parity.py:429:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174624EF9B0>
cursor = <sqlite3.Cursor object at 0x00000174624F6BC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462516A20>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CHECK constraint failed: chk_canonical_fact_scenario
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
___________ test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-zero-fallback-value] ____________

self = <sqlalchemy.engine.base.Connection object at 0x0000017462533BC0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000017462516870>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462514470>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000017462516870>
cursor = <sqlite3.Cursor object at 0x0000017462A1C840>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462514470>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CHECK constraint failed: chk_canonical_fact_scenario

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_null_variants_are_rej2\f02_metadata.sqlite)
case = 'zero-fallback-value', trigger_name = 'trg_f02_zero_fallback_value_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
update_sql = 'UPDATE canonical_financial_facts SET value_integer=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...2,'INSTANT',NULL,NULL,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize(
        "case,trigger_name,seed_sql,update_sql,insert_sql",
        F02_BEHAVIOR_CASES,
        ids=[case[0] for case in F02_BEHAVIOR_CASES],
    )
    def test_f02_null_variants_are_rejected_on_full_supported_schemas(
        f02_lineage_engine, case, trigger_name, seed_sql, update_sql, insert_sql
    ):
        with f02_lineage_engine.connect() as connection:
            trigger_exists = connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": trigger_name}).first()
        assert trigger_exists is not None
        update_trigger = trigger_name.replace("_insert", "_update")
        with f02_lineage_engine.connect() as connection:
            assert connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": update_trigger}).first() is not None

        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(seed_sql)

src\tests\test_schema_integrity_parity.py:429:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000017462516870>
cursor = <sqlite3.Cursor object at 0x0000017462A1C840>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462514470>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CHECK constraint failed: chk_canonical_fact_scenario
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_______________ test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-duration-basis] ________________

self = <sqlalchemy.engine.base.Connection object at 0x00000174624EECC0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000017462401B20>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174624EE630>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000017462401B20>
cursor = <sqlite3.Cursor object at 0x0000017462B5FAC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174624EE630>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_null_variants_are_rej7\f02_clean.sqlite)
case = 'duration-basis', trigger_name = 'trg_f02_duration_basis_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
update_sql = 'UPDATE canonical_financial_facts SET duration_basis=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,'DURATION',NULL,5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize(
        "case,trigger_name,seed_sql,update_sql,insert_sql",
        F02_BEHAVIOR_CASES,
        ids=[case[0] for case in F02_BEHAVIOR_CASES],
    )
    def test_f02_null_variants_are_rejected_on_full_supported_schemas(
        f02_lineage_engine, case, trigger_name, seed_sql, update_sql, insert_sql
    ):
        with f02_lineage_engine.connect() as connection:
            trigger_exists = connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": trigger_name}).first()
        assert trigger_exists is not None
        update_trigger = trigger_name.replace("_insert", "_update")
        with f02_lineage_engine.connect() as connection:
            assert connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": update_trigger}).first() is not None

        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(seed_sql)

src\tests\test_schema_integrity_parity.py:429:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000017462401B20>
cursor = <sqlite3.Cursor object at 0x0000017462B5FAC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174624EE630>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_____________ test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-zero-fallback-value] _____________

self = <sqlalchemy.engine.base.Connection object at 0x000001746258AC60>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000017462515C10>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174613521B0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000017462515C10>
cursor = <sqlite3.Cursor object at 0x00000174628894C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174613521B0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_null_variants_are_rej8\f02_clean.sqlite)
case = 'zero-fallback-value', trigger_name = 'trg_f02_zero_fallback_value_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
update_sql = 'UPDATE canonical_financial_facts SET value_integer=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...2,'INSTANT',NULL,NULL,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize(
        "case,trigger_name,seed_sql,update_sql,insert_sql",
        F02_BEHAVIOR_CASES,
        ids=[case[0] for case in F02_BEHAVIOR_CASES],
    )
    def test_f02_null_variants_are_rejected_on_full_supported_schemas(
        f02_lineage_engine, case, trigger_name, seed_sql, update_sql, insert_sql
    ):
        with f02_lineage_engine.connect() as connection:
            trigger_exists = connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": trigger_name}).first()
        assert trigger_exists is not None
        update_trigger = trigger_name.replace("_insert", "_update")
        with f02_lineage_engine.connect() as connection:
            assert connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": update_trigger}).first() is not None

        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(seed_sql)

src\tests\test_schema_integrity_parity.py:429:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000017462515C10>
cursor = <sqlite3.Cursor object at 0x00000174628894C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174613521B0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
___________ test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis] ____________

self = <sqlalchemy.engine.base.Connection object at 0x00000174625CADE0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174625CBFE0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174625C9E20>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174625CBFE0>
cursor = <sqlite3.Cursor object at 0x000001746264EEC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174625C9E20>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_null_variants_are_rej13\f02_historical_v9.sqlite)
case = 'duration-basis', trigger_name = 'trg_f02_duration_basis_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
update_sql = 'UPDATE canonical_financial_facts SET duration_basis=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,'DURATION',NULL,5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize(
        "case,trigger_name,seed_sql,update_sql,insert_sql",
        F02_BEHAVIOR_CASES,
        ids=[case[0] for case in F02_BEHAVIOR_CASES],
    )
    def test_f02_null_variants_are_rejected_on_full_supported_schemas(
        f02_lineage_engine, case, trigger_name, seed_sql, update_sql, insert_sql
    ):
        with f02_lineage_engine.connect() as connection:
            trigger_exists = connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": trigger_name}).first()
        assert trigger_exists is not None
        update_trigger = trigger_name.replace("_insert", "_update")
        with f02_lineage_engine.connect() as connection:
            assert connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": update_trigger}).first() is not None

        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(seed_sql)

src\tests\test_schema_integrity_parity.py:429:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174625CBFE0>
cursor = <sqlite3.Cursor object at 0x000001746264EEC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174625C9E20>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_________ test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value] _________

self = <sqlalchemy.engine.base.Connection object at 0x0000017462515880>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174625C9A00>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174625CA450>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174625C9A00>
cursor = <sqlite3.Cursor object at 0x000001746266A740>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174625CA450>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_null_variants_are_rej14\f02_historical_v9.sqlite)
case = 'zero-fallback-value', trigger_name = 'trg_f02_zero_fallback_value_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
update_sql = 'UPDATE canonical_financial_facts SET value_integer=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...2,'INSTANT',NULL,NULL,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize(
        "case,trigger_name,seed_sql,update_sql,insert_sql",
        F02_BEHAVIOR_CASES,
        ids=[case[0] for case in F02_BEHAVIOR_CASES],
    )
    def test_f02_null_variants_are_rejected_on_full_supported_schemas(
        f02_lineage_engine, case, trigger_name, seed_sql, update_sql, insert_sql
    ):
        with f02_lineage_engine.connect() as connection:
            trigger_exists = connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": trigger_name}).first()
        assert trigger_exists is not None
        update_trigger = trigger_name.replace("_insert", "_update")
        with f02_lineage_engine.connect() as connection:
            assert connection.execute(text(
                "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
            ), {"name": update_trigger}).first() is not None

        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(seed_sql)

src\tests\test_schema_integrity_parity.py:429:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174625C9A00>
cursor = <sqlite3.Cursor object at 0x000001746266A740>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174625CA450>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
____________ test_f02_valid_controls_are_accepted_on_full_supported_schemas[metadata-duration-control] _____________

self = <sqlalchemy.engine.base.Connection object at 0x0000017462652210>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174626502C0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174625CB1A0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174626502C0>
cursor = <sqlite3.Cursor object at 0x000001746136BDC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174625CB1A0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CHECK constraint failed: chk_canonical_fact_scenario

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_valid_controls_are_ac1\f02_metadata.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:509:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174626502C0>
cursor = <sqlite3.Cursor object at 0x000001746136BDC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000174625CB1A0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CHECK constraint failed: chk_canonical_fact_scenario
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
__________ test_f02_valid_controls_are_accepted_on_full_supported_schemas[metadata-zero-fallback-control] __________

self = <sqlalchemy.engine.base.Connection object at 0x000001746269BE90>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001746269BFE0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462698FB0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001746269BFE0>
cursor = <sqlite3.Cursor object at 0x0000017462A487C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462698FB0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CHECK constraint failed: chk_canonical_fact_scenario

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_valid_controls_are_ac2\f02_metadata.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:509:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001746269BFE0>
cursor = <sqlite3.Cursor object at 0x0000017462A487C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462698FB0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CHECK constraint failed: chk_canonical_fact_scenario
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
______________ test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-duration-control] ______________

self = <sqlalchemy.engine.base.Connection object at 0x000001746258C3E0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174625C8FE0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001746258DC70>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174625C8FE0>
cursor = <sqlite3.Cursor object at 0x00000174623EF8C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001746258DC70>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_valid_controls_are_ac7\f02_clean.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:509:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174625C8FE0>
cursor = <sqlite3.Cursor object at 0x00000174623EF8C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001746258DC70>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
___________ test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-zero-fallback-control] ____________

self = <sqlalchemy.engine.base.Connection object at 0x0000017462531EE0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001746258FAD0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001746258F2F0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001746258FAD0>
cursor = <sqlite3.Cursor object at 0x00000174623DC240>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001746258F2F0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_valid_controls_are_ac8\f02_clean.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:509:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001746258FAD0>
cursor = <sqlite3.Cursor object at 0x00000174623DC240>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001746258F2F0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
__________ test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control] __________

self = <sqlalchemy.engine.base.Connection object at 0x00000174623C2900>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001746241D520>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462516F90>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001746241D520>
cursor = <sqlite3.Cursor object at 0x000001746257B1C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462516F90>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_valid_controls_are_ac13\f02_historical_v9.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:509:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001746241D520>
cursor = <sqlite3.Cursor object at 0x000001746257B1C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462516F90>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_______ test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control] ________

self = <sqlalchemy.engine.base.Connection object at 0x00000174625162D0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174624005F0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462514860>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174624005F0>
cursor = <sqlite3.Cursor object at 0x00000174623CF0C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462514860>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1_diag\test_f02_valid_controls_are_ac14\f02_historical_v9.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:509:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1781: in exec_driver_sql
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000174624005F0>
cursor = <sqlite3.Cursor object at 0x00000174623CF0C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000017462514860>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,scenario,value_conversion_policy) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1','BASE','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
============================================= short test summary info ==============================================
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-duration-basis] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CHECK constraint failed: chk_canonical_fact_scenario
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-zero-fallback-value] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CHECK constraint failed: chk_canonical_fact_scenario
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-duration-basis] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-zero-fallback-value] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[metadata-duration-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CHECK constraint failed: chk_canonical_fact_scenario
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[metadata-zero-fallback-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CHECK constraint failed: chk_canonical_fact_scenario
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-duration-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-zero-fallback-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
12 failed, 37 passed in 673.68s (0:11:13)