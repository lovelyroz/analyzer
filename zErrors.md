(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w1 src\tests\test_schema_integrity_parity.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_stage1_database_integrity.py src\tests\test_task017_model_constraints.py src\tests\test_canonical_writer.py src\tests\test_template_catalog_repository.py
..............FF....FF....FF....FF....FF....FF...........................................F................... [ 60%]
......................................................................                                        [100%]
===================================================== FAILURES =====================================================
______________ test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-duration-basis] ______________

self = <sqlalchemy.engine.base.Connection object at 0x000002123F8480B0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123F8CF9B0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F848A70>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123F8CF9B0>
cursor = <sqlite3.Cursor object at 0x000002123F8BBEC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F848A70>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: NOT NULL constraint failed: canonical_financial_facts.scenario

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_null_variants_are_rej1\f02_metadata.sqlite)
case = 'duration-basis', trigger_name = 'trg_f02_duration_basis_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
update_sql = 'UPDATE canonical_financial_facts SET duration_basis=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...source_currency,source_scale) VALUES (2,2,2,2,2,'DURATION',NULL,5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"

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

src\tests\test_schema_integrity_parity.py:421:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123F8CF9B0>
cursor = <sqlite3.Cursor object at 0x000002123F8BBEC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F848A70>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: canonical_financial_facts.scenario
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
___________ test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-zero-fallback-value] ____________

self = <sqlalchemy.engine.base.Connection object at 0x000002123F83C4D0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123F5EDA90>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F849430>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123F5EDA90>
cursor = <sqlite3.Cursor object at 0x000002123F8B8940>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F849430>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: NOT NULL constraint failed: canonical_financial_facts.scenario

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_null_variants_are_rej2\f02_metadata.sqlite)
case = 'zero-fallback-value', trigger_name = 'trg_f02_zero_fallback_value_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
update_sql = 'UPDATE canonical_financial_facts SET value_integer=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,source_currency,source_scale) VALUES (2,2,2,2,2,'INSTANT',NULL,NULL,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"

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

src\tests\test_schema_integrity_parity.py:421:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123F5EDA90>
cursor = <sqlite3.Cursor object at 0x000002123F8B8940>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F849430>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: canonical_financial_facts.scenario
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_______________ test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-duration-basis] ________________

self = <sqlalchemy.engine.base.Connection object at 0x000002123F83CC50>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123F84AB70>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F83EB40>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123F84AB70>
cursor = <sqlite3.Cursor object at 0x00000212400AA4C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F83EB40>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_null_variants_are_rej7\f02_clean.sqlite)
case = 'duration-basis', trigger_name = 'trg_f02_duration_basis_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
update_sql = 'UPDATE canonical_financial_facts SET duration_basis=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...source_currency,source_scale) VALUES (2,2,2,2,2,'DURATION',NULL,5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"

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

src\tests\test_schema_integrity_parity.py:421:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123F84AB70>
cursor = <sqlite3.Cursor object at 0x00000212400AA4C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F83EB40>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_____________ test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-zero-fallback-value] _____________

self = <sqlalchemy.engine.base.Connection object at 0x000002123FFE56D0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123CD7EC30>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE7650>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123CD7EC30>
cursor = <sqlite3.Cursor object at 0x0000021240165A40>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE7650>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_null_variants_are_rej8\f02_clean.sqlite)
case = 'zero-fallback-value', trigger_name = 'trg_f02_zero_fallback_value_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
update_sql = 'UPDATE canonical_financial_facts SET value_integer=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,source_currency,source_scale) VALUES (2,2,2,2,2,'INSTANT',NULL,NULL,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"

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

src\tests\test_schema_integrity_parity.py:421:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123CD7EC30>
cursor = <sqlite3.Cursor object at 0x0000021240165A40>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE7650>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
___________ test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis] ____________

self = <sqlalchemy.engine.base.Connection object at 0x00000212400280E0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FF91CD0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002124002A030>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FF91CD0>
cursor = <sqlite3.Cursor object at 0x000002123F8BB940>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002124002A030>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_null_variants_are_rej13\f02_historical_v9.sqlite)
case = 'duration-basis', trigger_name = 'trg_f02_duration_basis_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
update_sql = 'UPDATE canonical_financial_facts SET duration_basis=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...source_currency,source_scale) VALUES (2,2,2,2,2,'DURATION',NULL,5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"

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

src\tests\test_schema_integrity_parity.py:421:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FF91CD0>
cursor = <sqlite3.Cursor object at 0x000002123F8BB940>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002124002A030>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_________ test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value] _________

self = <sqlalchemy.engine.base.Connection object at 0x000002123CE6E3C0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123CE6C320>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000021240028D40>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123CE6C320>
cursor = <sqlite3.Cursor object at 0x00000212403064C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000021240028D40>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_null_variants_are_rej14\f02_historical_v9.sqlite)
case = 'zero-fallback-value', trigger_name = 'trg_f02_zero_fallback_value_insert'
seed_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
update_sql = 'UPDATE canonical_financial_facts SET value_integer=NULL WHERE fact_id=1'
insert_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...,source_currency,source_scale) VALUES (2,2,2,2,2,'INSTANT',NULL,NULL,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"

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

src\tests\test_schema_integrity_parity.py:421:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123CE6C320>
cursor = <sqlite3.Cursor object at 0x00000212403064C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000021240028D40>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
____________ test_f02_valid_controls_are_accepted_on_full_supported_schemas[metadata-duration-control] _____________

self = <sqlalchemy.engine.base.Connection object at 0x000002123FF93C80>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FF90740>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FF922A0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FF90740>
cursor = <sqlite3.Cursor object at 0x000002123CE329C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FF922A0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: NOT NULL constraint failed: canonical_financial_facts.scenario

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_valid_controls_are_ac1\f02_metadata.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:497:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FF90740>
cursor = <sqlite3.Cursor object at 0x000002123CE329C0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FF922A0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: canonical_financial_facts.scenario
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
__________ test_f02_valid_controls_are_accepted_on_full_supported_schemas[metadata-zero-fallback-control] __________

self = <sqlalchemy.engine.base.Connection object at 0x000002123F6C9220>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FF92060>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FF90D10>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FF92060>
cursor = <sqlite3.Cursor object at 0x000002123F8FFF40>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FF90D10>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: NOT NULL constraint failed: canonical_financial_facts.scenario

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_valid_controls_are_ac2\f02_metadata.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:497:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FF92060>
cursor = <sqlite3.Cursor object at 0x000002123F8FFF40>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FF90D10>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: canonical_financial_facts.scenario
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
______________ test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-duration-control] ______________

self = <sqlalchemy.engine.base.Connection object at 0x000002123FFE39B0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FFE0320>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE1160>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FFE0320>
cursor = <sqlite3.Cursor object at 0x000002123FF4CBC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE1160>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_valid_controls_are_ac7\f02_clean.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:497:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FFE0320>
cursor = <sqlite3.Cursor object at 0x000002123FF4CBC0>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE1160>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
___________ test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-zero-fallback-control] ____________

self = <sqlalchemy.engine.base.Connection object at 0x000002123FAAB890>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FFE1730>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE1C40>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FFE1730>
cursor = <sqlite3.Cursor object at 0x000002124027EF40>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE1C40>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_valid_controls_are_ac8\f02_clean.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:497:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FFE1730>
cursor = <sqlite3.Cursor object at 0x000002124027EF40>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE1C40>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
__________ test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control] __________

self = <sqlalchemy.engine.base.Connection object at 0x000002123F83DA30>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FAE5040>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F83CE90>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FAE5040>
cursor = <sqlite3.Cursor object at 0x000002123F902840>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F83CE90>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_valid_controls_are_ac13\f02_historical_v9.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:497:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FAE5040>
cursor = <sqlite3.Cursor object at 0x000002123F902840>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...ource_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123F83CE90>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_______ test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control] ________

self = <sqlalchemy.engine.base.Connection object at 0x000002123FAE4950>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FACF530>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE1010>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FACF530>
cursor = <sqlite3.Cursor object at 0x000002123FF35340>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE1010>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: CANONICAL_VALUE_CONVERSION_POLICY_INVALID

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

f02_lineage_engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w1\test_f02_valid_controls_are_ac14\f02_historical_v9.sqlite)
valid_sql = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"

    @pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
        "instant-control", "duration-control", "zero-fallback-control",
        "industry-control", "approved-control", "retired-control",
    ))
    def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
        f02_lineage_engine, valid_sql
    ):
        with f02_lineage_engine.begin() as connection:
>           connection.exec_driver_sql(valid_sql)

src\tests\test_schema_integrity_parity.py:497:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002123FACF530>
cursor = <sqlite3.Cursor object at 0x000002123FF35340>
statement = "INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,d...nit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002123FFE1010>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
E       [SQL: INSERT INTO canonical_financial_facts (fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale) VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
________________________ test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen ________________________

    def test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)
        assert runner.upgrade() == 19
        with engine.begin() as connection:
            # Use the runner's exact legacy-v9 history names for the shared suffix.
            connection.execute(text(
                "UPDATE schema_migrations SET name='codal_excel_source_metadata' WHERE version=9"
            ))
            for version, name in (
                (10, "canonical_jalali_excel_writer_after_legacy_v9"),
                (11, "market_fx_approval_scope_schema_after_legacy_v9"),
                (12, "canonical_share_history_after_legacy_v9"),
                (13, "valid_jalali_and_derived_input_guards_after_legacy_v9"),
                (14, "company_report_template_catalog_after_legacy_v9"),
                (15, "template_catalog_guard_hardening_after_legacy_v9"),
                (16, "template_catalog_mutation_hardening_after_legacy_v9"),
                (17, "canonical_value_conversion_policy_after_legacy_v9"),
                (18, "shared_bank_template_scope_after_legacy_v9"),
            ):
                connection.execute(text(
                    "UPDATE schema_migrations SET name=:name WHERE version=:version"
                ), {"name": name, "version": version})
        LegacyForecastBase.metadata.create_all(bind=engine)
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO raw_financial_facts "
                "(company_id, report_version_id, period_id, raw_item_name) "
                "VALUES (1, 1, 1, 'task056-legacy-raw-sentinel')"
            ))
            connection.execute(text(
                "INSERT INTO normalized_financial_facts "
                "(company_id, period_id, metric_id, raw_fact_id, value_irr, "
                "source_report_version_id, quality_status) "
                "VALUES (1, 1, 1, 1, 789, 1, 'VALID')"
            ))
>       assert runner.upgrade() == 20
               ^^^^^^^^^^^^^^^^

src\tests\test_stage1_database_integrity.py:189:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <src.migrations.runner.MigrationRunner object at 0x000002124001B980>

    def upgrade(self) -> int:
        _ensure_migration_table(self.engine)
        current = self.current_version()

        with self.engine.connect() as connection:
            v9_name = connection.execute(text(
                "SELECT name FROM schema_migrations WHERE version = 9"
            )).scalar_one_or_none() if current >= 9 else None

        if current >= 9 and v9_name not in {
            "canonical_jalali_excel_writer",
            "codal_excel_source_metadata",
        }:
            raise RuntimeError(
                "Migration 9 history is unknown; refusing to reinterpret or upgrade this database."
            )

        legacy_v9 = v9_name == "codal_excel_source_metadata"
        migrations = (
            _legacy_v9_recovery_migration_list()
            if legacy_v9 else tuple(_migration_list())
        )

        # Validate every already-applied post-v9 migration against the selected
        # lineage before applying anything. A mixed or unknown lineage fails closed.
        expected_applied = {m.version: m.name for m in migrations}
        if current >= 10:
            with self.engine.connect() as connection:
                applied = dict(connection.execute(text(
                    "SELECT version, name FROM schema_migrations WHERE version >= 10 ORDER BY version"
                )).all())
            for version, name in applied.items():
                if expected_applied.get(version) != name:
>                   raise RuntimeError(
                        f"Migration history conflict at version {version}: "
                        "the recorded migration does not match the selected lineage."
                    )
E                   RuntimeError: Migration history conflict at version 19: the recorded migration does not match the selected lineage.

src\migrations\runner.py:1439: RuntimeError
============================================= short test summary info ==============================================
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-duration-basis] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: canonical_financial_facts.sc...
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[metadata-zero-fallback-value] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: canonical_financial_facts.sc...
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-duration-basis] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-zero-fallback-value] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[metadata-duration-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: canonical_financial_facts.sc...
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[metadata-zero-fallback-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: canonical_financial_facts.sc...
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-duration-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-zero-fallback-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CANONICAL_VALUE_CONVERSION_POLICY_INVALID
FAILED src/tests/test_stage1_database_integrity.py::test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen - RuntimeError: Migration history conflict at version 19: the recorded migration does not match the selected lineage.
13 failed, 166 passed in 2876.79s (0:47:56)