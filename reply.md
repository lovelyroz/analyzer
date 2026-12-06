(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src/tests/test_canonical_writer.py -q
........................                                                                                      [100%]
24 passed in 9.87s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src/tests/test_canonical_stage5_adapter.py -q
...........F.                                                                                                 [100%]
===================================================== FAILURES =====================================================
____________________ test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts ____________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020AB8DB9A60>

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
        monkeypatch.setattr(
            "src.forecast.canonical_adapter.load_canonical_weighted_shares",
            lambda *_args, **_kwargs: share_result,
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

        result = service.generate_forecast(
            object(), 7, 88, trend_result=None,
            data_cutoff_datetime=datetime(2025, 2, 1),
            canonical_metric_bindings=bindings,
        )

        assert captured["recent_run_rate_revenue"] == 100
        assert captured["forecast_weighted_average_shares"] == 0.0
        sources = [ref.source for ref in captured["input_refs"]]
        assert "canonical_financial_facts" in sources
>       assert "derived_from_normalized_financial_facts" in sources
E       AssertionError: assert 'derived_from_normalized_financial_facts' in ['canonical_financial_facts', 'derived_from_canonical_financial_facts', 'derived_from_canonical_financial_facts', 'canonical_share_history']

src\tests\test_canonical_stage5_adapter.py:283: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_canonical_stage5_adapter.py::test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts - AssertionError: assert 'derived_from_normalized_financial_facts' in ['canonical_financial_facts', 'derived_from_...
1 failed, 12 passed in 1.04s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src/tests/test_stage5_forecast.py -q
............................................................................................................. [ 35%]
............................................................................................................. [ 70%]
..........................................................................................                    [100%]
308 passed in 2.38s