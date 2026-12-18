(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src/tests/test_company_registration_ui.py src/tests/test_stage1_rules.py src/tests/test_canonical_writer.py src/tests/test_canonical_share_history.py
......................................F........F..................................                               [100%]
====================================================== FAILURES =======================================================
_______________________ test_monthly_activity_ytd_fails_closed_without_company_fiscal_calendar ________________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-270\test_monthly_activity_ytd_fail0\canonical...p\pytest-of-Papa\pytest-270\test_monthly_activity_ytd_fail0\canonical.sqlite), autoflush=True, expire_on_commit=False))

    def test_monthly_activity_ytd_fails_closed_without_company_fiscal_calendar(db):
        _engine, factory = db
        with factory.begin() as session:
            shared_kinds = {"company", "industry", "metric", "source_unit", "source_currency", "source_scale"}
            for kind, identity, reference in _approval_rows("version-1", "MONTHLY_ACTIVITY"):
                if kind in shared_kinds or kind == "template":
                    continue
                session.add(CanonicalApproval(
                    approval_kind=kind, external_identity=identity, approval_ref=reference,
                    is_active=True,
                    scope_json=json.dumps(_approval_scope(kind, "MONTHLY_ACTIVITY", identity),
                                          sort_keys=True, separators=(",", ":")),
                ))
            session.delete(session.get(CanonicalCompanyFiscalCalendar, 1))
        plan = _plan(
            report_type_id="MONTHLY_ACTIVITY",
            period_identity=("DURATION", (1404, 1, 1), (1404, 2, 31)),
        )
>       with pytest.raises(CanonicalWriteError, match="FISCAL_YEAR_START_UNKNOWN"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'FISCAL_YEAR_START_UNKNOWN'
E         Actual message: 'COMPANY_PRE_REGISTRATION_INCOMPLETE'

src\tests\test_canonical_writer.py:917: AssertionError
________________________ test_generate_forecast_runs_real_canonical_query_adapter_and_service _________________________

self = <sqlalchemy.engine.base.Connection object at 0x000002633FC17590>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002633FA7A2D0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002633F8EBEC0>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000002633F8EBE90>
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

.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002633FA7A2D0>
cursor = <sqlite3.Cursor object at 0x00000263418266C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon...ive_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)'
parameters = (1, 1234, 1404, 1, 1, '2025-03-22 00:00:00.000000', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002633F8EBEC0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: UNIQUE constraint failed: canonical_share_observations.company_id, canonical_share_observations.effective_jalali_year, canonical_share_observations.effective_jalali_month, canonical_share_observations.effective_jalali_day

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-270\test_generate_forecast_runs_re0\canonical...p\pytest-of-Papa\pytest-270\test_generate_forecast_runs_re0\canonical.sqlite), autoflush=True, expire_on_commit=False))
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000002633FB29550>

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

            # The primary fixture already has the immutable software-use lifecycle.
            # Add a historically recorded baseline observation for this PIT scenario.
            session.add(CanonicalShareObservation(
                company_id=company_id, shares_outstanding=1_234,
                effective_jalali_year=1404, effective_jalali_month=1,
                effective_jalali_day=1, recorded_at=datetime(2025, 3, 22),
                recorded_by="integration-test",
                change_reason="Initial software-use baseline",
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

src\tests\test_canonical_writer.py:1230:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000002633FA7A2D0>
cursor = <sqlite3.Cursor object at 0x00000263418266C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon...ive_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)'
parameters = (1, 1234, 1404, 1, 1, '2025-03-22 00:00:00.000000', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000002633F8EBEC0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: canonical_share_observations.company_id, canonical_share_observations.effective_jalali_year, canonical_share_observations.effective_jalali_month, canonical_share_observations.effective_jalali_day
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)]
E       [parameters: (1, 1234, 1404, 1, 1, '2025-03-22 00:00:00.000000', 'integration-test', 'Initial software-use baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_writer.py::test_monthly_activity_ytd_fails_closed_without_company_fiscal_calendar - AssertionError: Regex pattern did not match.
FAILED src/tests/test_canonical_writer.py::test_generate_forecast_runs_real_canonical_query_adapter_and_service - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: canonical_share_observations.comp...
2 failed, 80 passed in 12.50s