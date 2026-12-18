(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src/tests/test_company_registration_ui.py src/tests/test_stage1_rules.py src/tests/test_canonical_writer.py src/tests/test_canonical_share_history.py
...............................................F..................................                               [100%]
====================================================== FAILURES =======================================================
________________________ test_generate_forecast_runs_real_canonical_query_adapter_and_service _________________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-271\test_generate_forecast_runs_re0\canonical...p\pytest-of-Papa\pytest-271\test_generate_forecast_runs_re0\canonical.sqlite), autoflush=True, expire_on_commit=False))
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000002114B8088F0>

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

            # The common fixture baseline is recorded before the PIT cutoff;
            # do not insert a duplicate observation for the same effective date.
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

        forecast_result = run_service()
        share_audit = forecast_result.assumptions["canonical_share_history"]
        assert share_audit["window_start_jalali"] == (1404, 7, 1)
        assert share_audit["window_end_jalali"] == (1404, 9, 30)

        context = captured["context"]
        refs = context["input_refs"]
        assert captured["industry_code"] == "BANK"
        assert captured["period_id"] == forecast_period_id
        assert context["recent_run_rate_revenue"] == 110_000_000
>       assert context["forecast_weighted_average_shares"] == 1_234
E       assert 1000.0 == 1234

src\tests\test_canonical_writer.py:1282: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_writer.py::test_generate_forecast_runs_real_canonical_query_adapter_and_service - assert 1000.0 == 1234
1 failed, 81 passed in 12.25s