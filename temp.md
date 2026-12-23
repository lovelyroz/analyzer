(analyzer) PS D:\winprojects\analyzer> pytest -q src/tests/test_company_fiscal_calendar_service.py src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_stage5_forecast.py src/tests/test_canonical_queries.py src/tests/test_stage7_valuation.py src/tests/test_stage9_decision.py
.....................FF......................................................................................... [ 21%]
................................................................................................................ [ 42%]
................................................................................................................ [ 63%]
................................................................................................................ [ 84%]
.....................................................................................                            [100%]
====================================================== FAILURES =======================================================
_____________________ test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts ______________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001D169390E90>

    def test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts(monkeypatch):
        from types import SimpleNamespace

        from src.forecast import service
        from src.forecast.canonical_adapter import CanonicalStage5Input, CanonicalWeightedShares

        bindings = _bindings()
        adapted = CanonicalStage5Input(
            facts={"REVENUE": 100, "OPERATING_PROFIT": 20, "NET_PROFIT": 10},
            input_refs=(ForecastInputRef("REVENUE", 1, datetime(2025, 1, 1), "canonical_financial_facts"),),
            periods=((1, (1404, 3, 31),
                      {"REVENUE": 100, "OPERATING_PROFIT": 20, "NET_PROFIT": 10},
                      (ForecastInputRef("REVENUE", 1, datetime(2025, 1, 1), "canonical_financial_facts"),)),),
        )
        monkeypatch.setattr(service, "load_industry_code", lambda *_: "BANK")
        monkeypatch.setattr(service, "load_share_history", lambda *_args, **_kwargs: pytest.fail("legacy read"))
        monkeypatch.setattr(service, "load_financial_facts", lambda *_args, **_kwargs: pytest.fail("legacy read"))
        monkeypatch.setattr(service, "load_financial_fact_periods", lambda *_args, **_kwargs: pytest.fail("legacy read"))
        monkeypatch.setattr("src.forecast.canonical_adapter.load_stage5_input", lambda *_args, **_kwargs: adapted)
        share_result = CanonicalWeightedShares(
            shares=0.0, status="AVAILABLE", reason=None,
            window_start_jalali=(1404, 1, 1), window_end_jalali=(1404, 1, 31),
            total_days=31,
            observations_used=((91, (1404, 1, 1), 0, datetime(2025, 1, 1, tzinfo=timezone.utc)),),
            input_refs=(ForecastInputRef(
                "canonical_share_observation:91:1404-01-01",
                available_at=datetime(2025, 1, 1, tzinfo=timezone.utc),
                source="canonical_share_history",
            ),),
        )
        captured_share_kwargs = {}

        def load_shares_stub(*_args, **kwargs):
            captured_share_kwargs.update(kwargs)
            return share_result

        monkeypatch.setattr(
            "src.forecast.canonical_adapter.load_canonical_weighted_shares",
            load_shares_stub,
        )
        captured = {}

        def fake_forecast(_self, *args, **_kwargs):
            captured.update(args[3])
            chain = SimpleNamespace(assumptions={})
            return SimpleNamespace(
                assumptions={}, scenario_forecasts=SimpleNamespace(
                    bear=chain, base=SimpleNamespace(assumptions={}),
                    bull=SimpleNamespace(assumptions={}),
                ),
            )

        monkeypatch.setattr(
            service.ForecastEngine, "generate_forecast",
            fake_forecast,
        )

>       result = service.generate_forecast(
            object(), 7, 88, trend_result=None,
            data_cutoff_datetime=datetime(2025, 2, 1),
            canonical_metric_bindings=bindings,
            canonical_target_period_start_jalali=(1404, 1, 1),
            canonical_target_period_end_jalali=(1404, 1, 31),
        )

src\tests\test_canonical_stage5_adapter.py:282:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\forecast\service.py:437: in generate_forecast
    _validate_forecast_period(session, company_id, forecast_period_id)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <object object at 0x000001D168DF4D60>, company_id = 7, forecast_period_id = 88

    def _validate_forecast_period(session: Session, company_id: int, forecast_period_id: int):
        """Require the output anchor period to belong to the forecast company."""
        from src.models.period import FinancialPeriod

        if type(company_id) is not int or company_id <= 0:
            raise ValueError("company_id must be a positive integer")
        if type(forecast_period_id) is not int or forecast_period_id <= 0:
            raise ValueError("forecast_period_id must be a positive integer")
>       period = session.get(FinancialPeriod, forecast_period_id)
                 ^^^^^^^^^^^
E       AttributeError: 'object' object has no attribute 'get'

src\forecast\service.py:78: AttributeError
________________________ test_generate_forecast_canonical_failure_does_not_fall_back_to_legacy ________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001D169392E40>

    def test_generate_forecast_canonical_failure_does_not_fall_back_to_legacy(monkeypatch):
        from src.forecast import service

        monkeypatch.setattr(service, "load_industry_code", lambda *_: "BANK")
        monkeypatch.setattr(service, "load_financial_facts", lambda *_args, **_kwargs: pytest.fail("legacy fallback"))
        monkeypatch.setattr(service, "load_financial_fact_periods", lambda *_args, **_kwargs: pytest.fail("legacy fallback"))

        def fail_canonical(*_args, **_kwargs):
            raise CanonicalReadError("CANONICAL_FACTS_MISSING")

        monkeypatch.setattr("src.forecast.canonical_adapter.load_stage5_input", fail_canonical)
        with pytest.raises(CanonicalReadError, match="CANONICAL_FACTS_MISSING"):
>           service.generate_forecast(
                object(), 7, 88, trend_result=None,
                data_cutoff_datetime=datetime(2025, 2, 1),
                canonical_metric_bindings=_bindings(),
                canonical_target_period_start_jalali=(1404, 1, 1),
                canonical_target_period_end_jalali=(1404, 1, 31),
            )

src\tests\test_canonical_stage5_adapter.py:318:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\forecast\service.py:437: in generate_forecast
    _validate_forecast_period(session, company_id, forecast_period_id)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <object object at 0x000001D168DF6BD0>, company_id = 7, forecast_period_id = 88

    def _validate_forecast_period(session: Session, company_id: int, forecast_period_id: int):
        """Require the output anchor period to belong to the forecast company."""
        from src.models.period import FinancialPeriod

        if type(company_id) is not int or company_id <= 0:
            raise ValueError("company_id must be a positive integer")
        if type(forecast_period_id) is not int or forecast_period_id <= 0:
            raise ValueError("forecast_period_id must be a positive integer")
>       period = session.get(FinancialPeriod, forecast_period_id)
                 ^^^^^^^^^^^
E       AttributeError: 'object' object has no attribute 'get'

src\forecast\service.py:78: AttributeError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_stage5_adapter.py::test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts - AttributeError: 'object' object has no attribute 'get'
FAILED src/tests/test_canonical_stage5_adapter.py::test_generate_forecast_canonical_failure_does_not_fall_back_to_legacy - AttributeError: 'object' object has no attribute 'get'
2 failed, 531 passed in 4.98s

(analyzer) PS D:\winprojects\analyzer> pytest -q src/tests/test_share_history.py

no tests ran in 0.02s
ERROR: file or directory not found: src/tests/test_share_history.py