(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python -m pytest -q src/tests/test_canonical_writer.py src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_share_history.py src/tests/test_stage5_forecast.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py
....................F.F...................................................................................... [ 26%]
............................................................................................................. [ 52%]
............................................................................................................. [ 78%]
............................................................................................                  [100%]
===================================================== FAILURES =====================================================
_______________________ test_generate_forecast_runs_real_canonical_query_adapter_and_service _______________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-182\test_generate_forecast_runs_re0\canonical...p\pytest-of-Papa\pytest-182\test_generate_forecast_runs_re0\canonical.sqlite), autoflush=True, expire_on_commit=False))
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001E83826CB60>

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
            session.flush()
            forecast_period_id = target_period.period_id

        bindings = {
            key: CanonicalMetricBinding(
                input_key=key, metric_id=metrics[key],
                temporal_type="INSTANT" if key == "TOTAL_EQUITY" else "DURATION",
                source_unit="unit-rial", source_currency="currency-irr",
                source_scale="scale-unit", duration_basis=None if key == "TOTAL_EQUITY" else "YTD",
                duration_aggregation=None if key == "TOTAL_EQUITY" else "ADDITIVE_YTD",
            )
            for key in keys
        }
        captured = {}
        actual_legacy_facts = forecast_service.load_financial_facts
        actual_legacy_periods = forecast_service.load_financial_fact_periods
        actual_legacy_shares = forecast_service.load_share_history

        def fail_legacy(*_args, **_kwargs):
            pytest.fail("Canonical service attempted a legacy financial/share read")

        monkeypatch.setattr(forecast_service, "load_financial_facts", fail_legacy)
        monkeypatch.setattr(forecast_service, "load_financial_fact_periods", fail_legacy)
        monkeypatch.setattr(forecast_service, "load_share_history", fail_legacy)

        def capture_engine(_self, company_id_arg, period_id_arg, industry_code, context, **kwargs):
            captured.update({"company_id": company_id_arg, "period_id": period_id_arg,
                             "industry_code": industry_code, "context": context,
                             "kwargs": kwargs})
            chains = [SimpleNamespace(assumptions={}) for _ in range(3)]
            return SimpleNamespace(
                assumptions={},
                scenario_forecasts=SimpleNamespace(bear=chains[0], base=chains[1], bull=chains[2]),
            )

        monkeypatch.setattr(forecast_service.ForecastEngine, "generate_forecast", capture_engine)
        cutoff = datetime(2025, 4, 15, tzinfo=timezone.utc)

        def run_service(selected_bindings=bindings, selected_company_id=company_id):
            with factory() as session:
                return forecast_service.generate_forecast(
                    session, selected_company_id, forecast_period_id, trend_result=None,
                    data_cutoff_datetime=cutoff, calculation_timestamp=cutoff,
                    canonical_metric_bindings=selected_bindings,
                    canonical_target_period_start_jalali=(1404, 7, 1),
                    canonical_target_period_end_jalali=(1404, 9, 30),
                )

>       forecast_result = run_service()
                          ^^^^^^^^^^^^^

src\tests\test_canonical_writer.py:856:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_canonical_writer.py:848: in run_service
    return forecast_service.generate_forecast(
src\forecast\service.py:387: in generate_forecast
    canonical_input = load_stage5_input(
src\forecast\canonical_adapter.py:554: in load_stage5_input
    validate_active_bank_metric_bindings(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x000001E83818EF00>, metric_ids = {2, 3, 4, 5}
require_currency_irr = True

    def validate_active_bank_metric_bindings(
        session: Session,
        metric_ids: Iterable[int],
        *, require_currency_irr: bool = False,
    ) -> dict[int, str]:
        """Require each caller-selected metric ID to be active, approved, and BANK-scoped."""
        requested = set(metric_ids)
        if not requested or any(type(metric_id) is not int or metric_id <= 0 for metric_id in requested):
            raise CanonicalReadError("CANONICAL_METRIC_BINDING_INVALID")
        metrics = session.scalars(select(FinancialMetric).where(
            FinancialMetric.metric_id.in_(tuple(sorted(requested)))
        )).all()
        by_id = {metric.metric_id: metric for metric in metrics}
        if set(by_id) != requested:
            raise CanonicalReadError("CANONICAL_METRIC_BINDING_MISSING")
        if any(metric.category != "BANK" for metric in metrics):
            raise CanonicalReadError("CANONICAL_METRIC_INDUSTRY_MISMATCH")
        # Stage 5's four canonical financial inputs are monetary report metrics.
        # Per-share, percentage, share-count and count metrics must never be bound
        # to these amount-valued Stage 5 keys.
        try:
            for metric in metrics:
>               conversion_policy_for_value_type(metric.value_type)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E               NameError: name 'conversion_policy_for_value_type' is not defined

src\forecast\canonical_adapter.py:341: NameError
____________________ test_stage5_loader_requires_approved_company_calendar_and_metric_bindings _____________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-182\test_stage5_loader_requires_ap0\canonical...p\pytest-of-Papa\pytest-182\test_stage5_loader_requires_ap0\canonical.sqlite), autoflush=True, expire_on_commit=False))

    def test_stage5_loader_requires_approved_company_calendar_and_metric_bindings(db):
        _engine, factory = db
        write_canonical_plan(_plan(), _metadata(), factory)
        with factory() as session:
            company_id = session.scalar(select(Company.company_id))
            revenue_id = session.scalar(select(FinancialMetric.metric_id).where(
                FinancialMetric.metric_code == "BANK_REV"
            ))
            ids = {"REVENUE": revenue_id}
            for key, code, flow_or_stock in (
                ("OPERATING_PROFIT", "BANK_OP", "FLOW"),
                ("NET_PROFIT", "BANK_NET", "FLOW"),
                ("TOTAL_EQUITY", "BANK_EQ", "STOCK"),
            ):
                metric = FinancialMetric(metric_code=code, metric_name=key,
                                         category="BANK", flow_or_stock=flow_or_stock)
                session.add(metric)
                session.flush()
                ref = f"approval-reader-{key.lower()}"
                external = f"reader-{key.lower()}"
                session.add(CanonicalApproval(
                    approval_kind="metric", external_identity=external,
                    approval_ref=ref, is_active=True,
                    scope_json=json.dumps({"industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
                ))
                session.add(CanonicalIdentityBinding(
                    identity_kind="metric", external_identity=external,
                    internal_id=metric.metric_id, approval_ref=ref, is_active=True,
                ))
                ids[key] = metric.metric_id
            session.commit()
            bindings = {
                key: CanonicalMetricBinding(
                    input_key=key, metric_id=ids[key],
                    temporal_type="INSTANT" if key == "TOTAL_EQUITY" else "DURATION",
                    duration_basis=None if key == "TOTAL_EQUITY" else "YTD",
                    duration_aggregation=None if key == "TOTAL_EQUITY" else "ADDITIVE_YTD",
                    source_unit="unit-rial", source_currency="currency-irr",
                    source_scale="scale-unit",
                )
                for key in ("REVENUE", "OPERATING_PROFIT", "NET_PROFIT", "TOTAL_EQUITY")
            }
>           result = load_stage5_input(
                session, company_id, cutoff=datetime(2025, 5, 1), bindings=bindings,
            )

src\tests\test_canonical_writer.py:1076:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\forecast\canonical_adapter.py:554: in load_stage5_input
    validate_active_bank_metric_bindings(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x000001E838403140>, metric_ids = {1, 2, 3, 4}
require_currency_irr = True

    def validate_active_bank_metric_bindings(
        session: Session,
        metric_ids: Iterable[int],
        *, require_currency_irr: bool = False,
    ) -> dict[int, str]:
        """Require each caller-selected metric ID to be active, approved, and BANK-scoped."""
        requested = set(metric_ids)
        if not requested or any(type(metric_id) is not int or metric_id <= 0 for metric_id in requested):
            raise CanonicalReadError("CANONICAL_METRIC_BINDING_INVALID")
        metrics = session.scalars(select(FinancialMetric).where(
            FinancialMetric.metric_id.in_(tuple(sorted(requested)))
        )).all()
        by_id = {metric.metric_id: metric for metric in metrics}
        if set(by_id) != requested:
            raise CanonicalReadError("CANONICAL_METRIC_BINDING_MISSING")
        if any(metric.category != "BANK" for metric in metrics):
            raise CanonicalReadError("CANONICAL_METRIC_INDUSTRY_MISMATCH")
        # Stage 5's four canonical financial inputs are monetary report metrics.
        # Per-share, percentage, share-count and count metrics must never be bound
        # to these amount-valued Stage 5 keys.
        try:
            for metric in metrics:
>               conversion_policy_for_value_type(metric.value_type)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E               NameError: name 'conversion_policy_for_value_type' is not defined

src\forecast\canonical_adapter.py:341: NameError
============================================= short test summary info ==============================================
FAILED src/tests/test_canonical_writer.py::test_generate_forecast_runs_real_canonical_query_adapter_and_service - NameError: name 'conversion_policy_for_value_type' is not defined
FAILED src/tests/test_canonical_writer.py::test_stage5_loader_requires_approved_company_calendar_and_metric_bindings - NameError: name 'conversion_policy_for_value_type' is not defined
2 failed, 417 passed in 26.48s