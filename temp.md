(analyzer) PS D:\winprojects\analyzer> python -m pytest -q src/tests/test_canonical_writer.py src/tests/test_canonical_share_history.py src/tests/test_migration_12_constraints.py src/tests/test_schema_integrity_parity.py src/tests/test_market_fx_atomic_ingestion.py src/tests/test_market_fx_adapters.py src/tests/test_template_catalog_repository.py src/tests/test_feed_profile_market_ingestion.py src/tests/test_feed_profile_fx_ingestion.py src/tests/test_rehearse_sqlite_migration_candidate.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_migration_2_foreign_key_retrofit.py src/tests/test_share_history_ui.py src/tests/test_stage1_rules.py src/tests/test_company_registration_ui.py src/tests/test_company_fiscal_calendar_ui.py
............................F..............................................................F.................... [ 40%]
................................................................................................................ [ 80%]
.....................................................                                                            [100%]
====================================================== FAILURES =======================================================
________________________ test_generate_forecast_runs_real_canonical_query_adapter_and_service _________________________

self = <sqlalchemy.engine.base.Connection object at 0x000001F385120500>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001F385044C20>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001F385148980>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001F385148C50>
parameters = [(1, 1234, 1404, 1, 1, '2025-03-22 00:00:00.000000', ...)]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001F385044C20>
cursor = <sqlite3.Cursor object at 0x000001F385136FC0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon...ive_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)'
parameters = (1, 1234, 1404, 1, 1, '2025-03-22 00:00:00.000000', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001F385148980>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_OBSERVATION_AUDIT_REQUIRED

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-261\test_generate_forecast_runs_re0\canonical...p\pytest-of-Papa\pytest-261\test_generate_forecast_runs_re0\canonical.sqlite), autoflush=True, expire_on_commit=False))
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001F384C68DD0>

    def test_generate_forecast_runs_real_canonical_query_adapter_and_service(db, monkeypatch):
        """Exercise the real SQLite read path through the Forecast service boundary."""
        _engine, factory = db
        import jdatetime

        keys = ("REVENUE", "OPERATING_PROFIT", "NET_PROFIT", "TOTAL_EQUITY")
        versions = {}
        with factory.begin() as session:
            company_id = session.scalar(select(Company.company_id).where(
                Company.codal_symbol == "company-1"))
            bank_industry_id = session.scalar(select(Industry.industry_id).where(
                Industry.industry_code == "BANK"))
            other_company = Company(
                ticker="TST2", company_name="Second Test Bank", industry_id=bank_industry_id,
                codal_symbol="company-2",
            )
            session.add(other_company)
            session.flush()
            other_company_id = other_company.company_id
            session.add_all([
                CanonicalApproval(
                    approval_kind="company", external_identity="company-2",
                    approval_ref="integration-company-2", is_active=True,
                    scope_json=json.dumps({"industry_code": "BANK"}, sort_keys=True,
                                          separators=(",", ":")),
                ),
                CanonicalApproval(
                    approval_kind="fiscal_year_start_month", external_identity="company-2:1",
                    approval_ref="integration-fiscal-2", is_active=True,
                    scope_json=json.dumps({"company_id": "company-2", "industry_code": "BANK"},
                                          sort_keys=True, separators=(",", ":")),
                ),
                CanonicalIdentityBinding(
                    identity_kind="company", external_identity="company-2",
                    internal_id=other_company_id, approval_ref="integration-company-2", is_active=True,
                ),
                CanonicalCompanyFiscalCalendar(
                    company_id=other_company_id, fiscal_year_start_month=1,
                    source_identity="integration-company-2-calendar",
                    approval_ref="integration-fiscal-2",
                ),
            ])
            metrics = {}
            for key in keys:
                metric = FinancialMetric(
                    metric_code="IT_" + key, metric_name="Integration " + key,
                    category="BANK", flow_or_stock="STOCK" if key == "TOTAL_EQUITY" else "FLOW",
                )
                session.add(metric)
                session.flush()
                metrics[key] = metric.metric_id
                external_identity = "integration-metric:" + key
                approval_ref = "integration-approval:" + key
                session.add(CanonicalApproval(
                    approval_kind="metric", external_identity=external_identity,
                    approval_ref=approval_ref, is_active=True,
                    scope_json=json.dumps({"industry_code": "BANK"}, sort_keys=True,
                                          separators=(",", ":")),
                ))
                session.add(CanonicalIdentityBinding(
                    identity_kind="metric", external_identity=external_identity,
                    internal_id=metric.metric_id, approval_ref=approval_ref, is_active=True,
                ))
            session.flush()

            report = CanonicalReport(
                external_report_id="forecast-integration-report", company_id=company_id,
                report_type_id="PERIODIC_FINANCIAL", title="Synthetic integration report",
            )
            dimension_set = CanonicalDimensionSet(canonical_key="forecast-integration-empty-dimensions")
            session.add_all([report, dimension_set])
            session.flush()
            dimension_set_id = dimension_set.dimension_set_id

            periods_by_month = {}
            for month, day in ((3, 31), (6, 31), (9, 30)):
                duration_period = CanonicalFinancialPeriod(
                    company_id=company_id, temporal_type="DURATION",
                    start_year=1404, start_month=1, start_day=1,
                    end_year=1404, end_month=month, end_day=day, months_length=month,
                )
                instant_period = CanonicalFinancialPeriod(
                    company_id=company_id, temporal_type="INSTANT",
                    start_year=1404, start_month=month, start_day=day,
                    end_year=1404, end_month=month, end_day=day, months_length=0,
                )
                session.add_all([duration_period, instant_period])
                session.flush()
                periods_by_month[month] = (duration_period, instant_period)
            q1_duration_period_id = periods_by_month[3][0].period_id

            version_specs = (
                ("version-1", 1, datetime(2025, 3, 1), False, False, 100),
                ("version-2", 2, datetime(2025, 4, 1), True, True, 110),
                # This higher-quality row is deliberately outside the PIT cutoff.
                ("version-3", 3, datetime(2025, 5, 1), True, True, 999),
            )
            for external_id, number, publication, audited, restated, amount in version_specs:
                version = CanonicalReportVersion(
                    canonical_report_id=report.canonical_report_id,
                    external_version_id="forecast-integration-" + external_id,
                    version_number=number, publication_datetime=publication,
                    is_audited=audited, is_restated=restated,
                    scenario_approval_ref="approval-scenario-actual",
                    source_identity="forecast-integration-source",
                    revision_identity="forecast-integration-" + external_id,
                    source_artifact_sha256=("c" if number == 1 else "d" if number == 2 else "e") * 64,
                    extraction_standard_id="standard-v1",
                    extraction_standard_approval_ref="approval-standard-v1",
                    template_id="template-fixture", template_version="1",
                    template_sha256="b" * 64, template_approval_ref="approval-template",
                    extraction_owner="integration-test",
                )
                session.add(version)
                session.flush()
                versions[external_id] = version.canonical_report_version_id

                for month, day, base in ((3, 31, amount), (6, 31, amount * 2), (9, 30, amount * 3)):
                    duration_period, instant_period = periods_by_month[month]
                    values = {
                        "REVENUE": base,
                        "OPERATING_PROFIT": base // 5,
                        "NET_PROFIT": base // 10,
                        "TOTAL_EQUITY": base * 2,
                    }
                    for key, value in values.items():
                        period = instant_period if key == "TOTAL_EQUITY" else duration_period
                        fact = CanonicalFinancialFact(
                            report_version_id=version.canonical_report_version_id,
                            period_id=period.period_id, metric_id=metrics[key],
                            dimension_set_id=dimension_set.dimension_set_id,
                            temporal_type=period.temporal_type,
                            duration_basis=None if key == "TOTAL_EQUITY" else "YTD",
                            value_integer=value * 1_000_000,
                            value_conversion_policy="BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1",
                            value_state="REPORTED_VALUE",
                            value_origin="SOURCE_REPORTED", source_unit="unit-rial",
                            source_currency="currency-irr", source_scale="scale-unit",
                            scenario="ACTUAL",
                        )
                        session.add(fact)
                        session.flush()
                        session.add(CanonicalFactProvenance(
                            fact_id=fact.fact_id, source_identity="fixture-workbook.xlsx",
                            revision_identity=external_id, source_artifact_sha256="f" * 64,
                            worksheet_ordinal=1, worksheet_name="Annual",
                            source_coordinate=f"{key}:{month}", source_value_kind="PRESENT_TEXT",
                            extraction_owner="integration-test", source_decimal_text=str(value),
                            source_token=str(value), approval_references_json="[]",
                        ))

            session.add(CompanySoftwareLifecycle(
                company_id=company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ))
            # The share-observation insert trigger validates the lifecycle start.
            # Flush it first because SQLAlchemy has no relationship ordering these
            # two independent ORM rows.
            session.flush()
            session.add(CanonicalShareObservation(
                company_id=company_id, shares_outstanding=1_234,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_at=datetime(2025, 3, 22),
            ))
            target_start = jdatetime.date(1404, 7, 1).togregorian()
            target_end = jdatetime.date(1404, 9, 30).togregorian()
            target_period = FinancialPeriod(
                company_id=company_id, period_type="QUARTER",
                start_date=target_start, end_date=target_end,
                fiscal_year=1404, fiscal_quarter=3, months_length=3, is_ytd=False,
            )
            session.add(target_period)
>           session.flush()

src\tests\test_canonical_writer.py:1156:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
Lib\site-packages\sqlalchemy\engine\base.py:1421: in execute
    return meth(
Lib\site-packages\sqlalchemy\sql\elements.py:526: in _execute_on_connection
    return connection._execute_clauseelement(
Lib\site-packages\sqlalchemy\engine\base.py:1643: in _execute_clauseelement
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001F385044C20>
cursor = <sqlite3.Cursor object at 0x000001F385136FC0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon...ive_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)'
parameters = (1, 1234, 1404, 1, 1, '2025-03-22 00:00:00.000000', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001F385148980>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_OBSERVATION_AUDIT_REQUIRED
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)]
E       [parameters: (1, 1234, 1404, 1, 1, '2025-03-22 00:00:00.000000', None, None, None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_ test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] _

self = <sqlalchemy.engine.base.Connection object at 0x000001F3FF94C200>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001F3864DD460>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001F385087D70>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001F385086330>, parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001F3864DD460>
cursor = <sqlite3.Cursor object at 0x000001F3849224C0>
statement = 'INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001F385087D70>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_OBSERVATION_AUDIT_REQUIRED

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

migrated_db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-261\test_direct_sql_insert_and_upd3\migration12.sqlite)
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
                connection.execute(text(
                    "INSERT INTO company_software_lifecycle "
                    "(company_id,software_use_start_jalali_year,"
                    "software_use_start_jalali_month,software_use_start_jalali_day) "
                    "VALUES (503,1403,1,1)"
                ))
>           connection.execute(text(insert_sql))

src\tests\test_migration_12_constraints.py:203:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
Lib\site-packages\sqlalchemy\engine\base.py:1421: in execute
    return meth(
Lib\site-packages\sqlalchemy\sql\elements.py:526: in _execute_on_connection
    return connection._execute_clauseelement(
Lib\site-packages\sqlalchemy\engine\base.py:1643: in _execute_clauseelement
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001F3864DD460>
cursor = <sqlite3.Cursor object at 0x000001F3849224C0>
statement = 'INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)'
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001F385087D70>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_OBSERVATION_AUDIT_REQUIRED
E       [SQL: INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_writer.py::test_generate_forecast_runs_real_canonical_query_adapter_and_service - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_OBSERVATION_AUDIT_REQUIRED
FAILED src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_OBSERVATION_AUDIT_REQUIRED
2 failed, 275 passed in 47.96s