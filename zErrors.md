(analyzer) PS D:\winprojects\analyzer> python -m pytest src/tests/test_stage7_valuation.py -q
F.....F..FFF.....FFF....FFF.FFF.FF.FFFFFFFF.........FFF.F..FFFF..F...F...................F.FF..F.F.......F... [ 85%]
...................                                                                                           [100%]
===================================================== FAILURES =====================================================
_________________________ test_jalali_service_uses_selected_price_and_preserves_provenance _________________________

market_session = (<sqlalchemy.orm.session.Session object at 0x000002EAE6A3D220>, 1)

    def test_jalali_service_uses_selected_price_and_preserves_provenance(market_session):
        session, company_id = market_session
        session.add(MarketDaily(
            company_id=company_id,
            jalali_year=1405,
            jalali_month=2,
            jalali_day=10,
            close_price=Decimal("990.00"),
            adjusted_close=Decimal("1000.00"),
            source="CSV_PROVIDER",
        ))
        session.flush()

        result = calculate_valuation_as_of_jalali(
            session, company_id, 101, make_forecast(), (1405, 2, 11), historical_pe_values=[7.0]
        )

        assert result.current_price == 1000.0
        assert result.scenarios["base"].forward_pe == round(1000.0 / 180.0, 4)
>       assert result.scenarios["base"].fair_value == 1260.0
E       AssertionError: assert None == 1260.0
E        +  where None = ScenarioValuation(scenario_name='base', target_pe=None, eps_forecast=180.0, forward_pe=5.5556, fair_value=None, upside_downside_pct=None, probability=0.6, flags=[]).fair_value

src\tests\test_stage7_valuation.py:52: AssertionError
_____________________________ test_valuation_engine_forward_pe_and_expected_fair_value _____________________________

    def test_valuation_engine_forward_pe_and_expected_fair_value():
        result = ValuationEngine().calculate_valuation(
            company_id=1,
            period_id=101,
            industry_code="PETROCHEMICAL",
            current_price=1000.0,
            forecast_result=make_forecast(),
            forecast_reliability_score=85.0,
            historical_pe_values=[6.5, 7.0, 8.0],
            probability_confidence=90.0,
        )

>       assert result.target_pe_source == "HISTORICAL_MEDIAN_PE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
E
E         - HISTORICAL_MEDIAN_PE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:183: AssertionError
_________________________________ test_industry_forward_pe_never_selects_target_pe _________________________________

    def test_industry_forward_pe_never_selects_target_pe():
        engine = ValuationEngine()
        forecast = make_forecast()
        seven = [6.0] * 7
        result = engine.calculate_valuation(1, 101, "PETROCHEMICAL", 1000.0, forecast, historical_pe_values=[7.0], industry_forward_pe_values=seven)
>       assert result.target_pe_source == "HISTORICAL_MEDIAN_PE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
E
E         - HISTORICAL_MEDIAN_PE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:220: AssertionError
____________________________________ test_industry_ttm_never_selects_target_pe _____________________________________

    def test_industry_ttm_never_selects_target_pe():
        result = ValuationEngine().calculate_valuation(
            1,
            101,
            "PETROCHEMICAL",
            1000.0,
            make_forecast(),
            industry_forward_pe_values=[6.0] * 7,
            industry_ttm_pe_values=[5.0, 6.0, 7.0],
        )
        assert result.target_pe_source == "INSUFFICIENT_DATA"
        assert result.scenarios["base"].target_pe is None
>       assert result.industry_ttm_pe_median == 6.0
E       AssertionError: assert None == 6.0
E        +  where None = ValuationResult(company_id=1, period_id=101, current_price=1000.0, expected_fair_value=None, margin_of_safety_pct=None...period_identity': 'NOT_VERIFIABLE', 'observation_date': 'NOT_PROVIDED', 'publication_availability': 'NOT_PROVIDED'}}}}).industry_ttm_pe_median

src\tests\test_stage7_valuation.py:242: AssertionError
_________________________ test_industry_inputs_cannot_change_target_or_relative_assessment _________________________

    def test_industry_inputs_cannot_change_target_or_relative_assessment():
        engine = ValuationEngine()
        common = dict(
            company_id=1,
            period_id=101,
            industry_code="PETROCHEMICAL",
            current_price=900.0,
            forecast_result=make_forecast(90.0, 100.0, 110.0),
            historical_pe_values=[6.0, 7.0, 8.0],
        )
        without_industry = engine.calculate_valuation(**common)
        with_industry = engine.calculate_valuation(
            **common,
            industry_forward_pe_values=[4.0] * 12,
            industry_ttm_pe_values=[20.0, 30.0],
        )

>       assert with_industry.target_pe_source == without_industry.target_pe_source == "HISTORICAL_MEDIAN_PE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
E
E         - HISTORICAL_MEDIAN_PE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:262: AssertionError
__________________ test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded ___________________

    def test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded():
        result = ValuationEngine().calculate_valuation(
            1,
            101,
            "PETROCHEMICAL",
            1000.0,
            make_forecast(),
            historical_pe_values=[7.0],
            scenario_pe_adjustments={"bear": -0.10, "base": 0.0, "bull": 0.10},
            scenario_pe_rationales={
                "bear": "Higher earnings and discount-rate risk reduces justified multiple.",
                "base": "Historical median is the neutral benchmark.",
                "bull": "Improved sustainable earnings quality supports a modest multiple premium.",
            },
        )
>       assert result.scenarios["bear"].target_pe == 6.3
E       AssertionError: assert None == 6.3
E        +  where None = ScenarioValuation(scenario_name='bear', target_pe=None, eps_forecast=150.0, forward_pe=6.6667, fair_value=None, upside_downside_pct=None, probability=0.2, flags=[]).target_pe

src\tests\test_stage7_valuation.py:368: AssertionError
__________________________________ test_alerts_include_severity_and_driver_focus ___________________________________

    def test_alerts_include_severity_and_driver_focus():
        result = ValuationEngine().calculate_valuation(
            1,
            101,
            "PETROCHEMICAL",
            1000.0,
            make_forecast(80.0, 180.0, 320.0),
            forecast_reliability_score=30.0,
            historical_pe_values=[7.0],
            probability_confidence=50.0,
        )
        assert any(alert.startswith("WARNING:LOW_FORECAST_RELIABILITY") for alert in result.alerts)
>       assert any(alert.startswith("INFO:TOP_DRIVER:") for alert in result.alerts)
E       assert False
E        +  where False = any(<generator object test_alerts_include_severity_and_driver_focus.<locals>.<genexpr> at 0x000002EAE7D146C0>)

src\tests\test_stage7_valuation.py:412: AssertionError
_________________________________ test_p2_sensitivity_drivers_present_and_bounded __________________________________

    def test_p2_sensitivity_drivers_present_and_bounded():
        from src.valuation.parameters import SENSITIVITY_PERTURBATION

        assert SENSITIVITY_PERTURBATION == 0.10
        result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=85.0, historical_pe_values=[7.0],
            probability_confidence=90.0,
        )
>       assert result.scenarios["base"].fair_value is not None
E       AssertionError: assert None is not None
E        +  where None = ScenarioValuation(scenario_name='base', target_pe=None, eps_forecast=180.0, forward_pe=5.5556, fair_value=None, upside_downside_pct=None, probability=0.6, flags=[]).fair_value

src\tests\test_stage7_valuation.py:426: AssertionError
________________________________ test_p2_alert_high_dispersion_threshold_boundaries ________________________________

    def test_p2_alert_high_dispersion_threshold_boundaries():
        from src.valuation.parameters import ALERT_THRESHOLDS, RISK_THRESHOLDS

        assert ALERT_THRESHOLDS["high_scenario_dispersion"] == 0.50
        assert RISK_THRESHOLDS["high_scenario_dispersion"] == 0.50
        engine = ValuationEngine()

        def run(bear, base, bull):
            return engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0,
                make_forecast(bear, base, bull), historical_pe_values=[7.0],
            )

        above = run(140.0, 200.0, 260.0)
>       assert above.metadata["scenario_dispersion"] is not None
E       assert None is not None

src\tests\test_stage7_valuation.py:524: AssertionError
____________________________________ test_p2_alert_divergence_ratios_boundaries ____________________________________

    def test_p2_alert_divergence_ratios_boundaries():
        from src.valuation.parameters import ALERT_THRESHOLDS

        assert ALERT_THRESHOLDS["benchmark_divergence_ratio"] == 1.50
        assert ALERT_THRESHOLDS["historical_divergence_ratio"] == 1.50
        assert ALERT_THRESHOLDS["industry_divergence_ratio"] == 1.50
        engine = ValuationEngine()
        above = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 900.0,
            make_forecast(90.0, 100.0, 110.0), historical_pe_values=[6.0],
        )
        assert above.scenarios["base"].forward_pe == 9.0
>       assert any("VALUATION_ABOVE_TARGET_PE" in a for a in above.alerts)
E       assert False
E        +  where False = any(<generator object test_p2_alert_divergence_ratios_boundaries.<locals>.<genexpr> at 0x000002EAE7D17ED0>)

src\tests\test_stage7_valuation.py:552: AssertionError
____________________________ test_v1_sector_examples_use_only_eps_and_target_pe_drivers ____________________________

    def test_v1_sector_examples_use_only_eps_and_target_pe_drivers():
        engine = ValuationEngine()
        nonfin = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=[7.0],
        )
        bank = engine.calculate_valuation(
            1, 101, "BANK", 1000.0, make_forecast(),
            historical_pe_values=[7.0],
        )
        holding = engine.calculate_valuation(
            1, 101, "HOLDING", 1000.0, make_forecast(),
            forecast_reliability_score=80.0, historical_pe_values=[7.0],
            nav_per_share=500.0,
        )
        for result in (nonfin, bank, holding):
>           assert set(result.valuation_driver_ranking) == {"EPS", "TARGET_PE"}
E           AssertionError: assert set() == {'EPS', 'TARGET_PE'}
E
E             Extra items in the right set:
E             'EPS'
E             'TARGET_PE'
E             Use -v to get more diff

src\tests\test_stage7_valuation.py:597: AssertionError
__________________________ test_v1_uses_stage5_eps_without_recalculating_from_net_profit ___________________________

    def test_v1_uses_stage5_eps_without_recalculating_from_net_profit():
        forecast = make_forecast(150.0, 180.0, 210.0)
        # Deliberately make net profit inconsistent with the supplied Stage 5 EPS.
        forecast.scenario_forecasts.bear.net_profit = 9_000.0
        forecast.scenario_forecasts.base.net_profit = 12_000.0
        forecast.scenario_forecasts.bull.net_profit = 15_000.0
        result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, forecast, historical_pe_values=[7.0],
        )
        assert [result.scenarios[name].eps_forecast for name in ("bear", "base", "bull")] == [150.0, 180.0, 210.0]
>       assert [result.scenarios[name].fair_value for name in ("bear", "base", "bull")] == [1050.0, 1260.0, 1470.0]
E       assert [None, None, None] == [1050.0, 1260.0, 1470.0]
E
E         At index 0 diff: None != 1050.0
E         Use -v to get more diff

src\tests\test_stage7_valuation.py:644: AssertionError
__________________________ test_v1_defers_undefined_flip_dependence_and_assumption_alerts __________________________

    def test_v1_defers_undefined_flip_dependence_and_assumption_alerts():
        from src.valuation.parameters import SENSITIVITY_PERTURBATION, VALUATION_THRESHOLDS

        assert SENSITIVITY_PERTURBATION == 0.10
        assert VALUATION_THRESHOLDS["attractive_expected_upside"] == 15.0
        assert VALUATION_THRESHOLDS["attractive_base_upside"] == 5.0
        engine = ValuationEngine()
        flip_base = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0,
            make_forecast(150.0, 150.0, 250.0), historical_pe_values=[7.0],
        )
>       assert flip_base.valuation_status == "ATTRACTIVE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'ATTRACTIVE'
E
E         - ATTRACTIVE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:658: AssertionError
______________________________ test_p3_sensitivity_recomputes_from_valuation_identity ______________________________

    def test_p3_sensitivity_recomputes_from_valuation_identity():
        from src.valuation.parameters import SENSITIVITY_PERTURBATION

        engine = ValuationEngine()
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=[7.0],
        )
        base = result.scenarios["base"]
>       assert base.fair_value is not None
E       AssertionError: assert None is not None
E        +  where None = ScenarioValuation(scenario_name='base', target_pe=None, eps_forecast=180.0, forward_pe=5.5556, fair_value=None, upside_downside_pct=None, probability=0.6, flags=[]).fair_value

src\tests\test_stage7_valuation.py:709: AssertionError
_____________________________________ test_p3_zero_and_negative_price_guarded ______________________________________

    def test_p3_zero_and_negative_price_guarded():
        engine = ValuationEngine()
        for price in (0.0, -100.0):
            result = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", price, make_forecast(),
                historical_pe_values=[7.0],
            )
            assert result.scenarios["base"].forward_pe is None
            assert result.margin_of_safety_pct is None
            # Upside cannot be computed without a valid price, so the
            # pre-existing INSUFFICIENT_DATA guard applies; fair value itself
            # (EPS x target P/E) stays valid and finite.
            assert result.valuation_status == "INSUFFICIENT_DATA"
>           assert result.scenarios["base"].fair_value == 1260.0
E           AssertionError: assert None == 1260.0
E            +  where None = ScenarioValuation(scenario_name='base', target_pe=None, eps_forecast=180.0, forward_pe=None, fair_value=None, upside_downside_pct=None, probability=0.6, flags=[]).fair_value

src\tests\test_stage7_valuation.py:757: AssertionError
___________________________________ test_p3_nonfinite_benchmark_series_filtered ____________________________________

    def test_p3_nonfinite_benchmark_series_filtered():
        import math

        engine = ValuationEngine()
        polluted = [7.0, float("nan"), float("inf"), -float("inf"), None, 7.0, 8.0]
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=polluted,
        )
>       assert result.target_pe_source == "HISTORICAL_MEDIAN_PE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
E
E         - HISTORICAL_MEDIAN_PE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:769: AssertionError
___________________________ test_p3_flip_dependence_alerts_remain_explicitly_unresolved ____________________________

    def test_p3_flip_dependence_alerts_remain_explicitly_unresolved():
        engine = ValuationEngine()
        flip_base = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0,
            make_forecast(150.0, 150.0, 250.0), historical_pe_values=[7.0],
        )
>       assert flip_base.valuation_status == "ATTRACTIVE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'ATTRACTIVE'
E
E         - ATTRACTIVE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:799: AssertionError
___________________________________ test_p4_peer_count_below_minimum_falls_back ____________________________________

    def test_p4_peer_count_below_minimum_falls_back():
        engine = ValuationEngine()
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=[7.0],
            industry_forward_pe_values=[6.0] * 7,
        )
>       assert result.industry_peer_count == 7
E       AssertionError: assert 0 == 7
E        +  where 0 = ValuationResult(company_id=1, period_id=101, current_price=1000.0, expected_fair_value=None, margin_of_safety_pct=None...period_identity': 'NOT_VERIFIABLE', 'observation_date': 'NOT_PROVIDED', 'publication_availability': 'NOT_PROVIDED'}}}}).industry_peer_count

src\tests\test_stage7_valuation.py:818: AssertionError
_______________________________ test_p4_peer_count_at_minimum_is_informational_only ________________________________

    def test_p4_peer_count_at_minimum_is_informational_only():
        result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            industry_forward_pe_values=[6.0] * 8,
        )
>       assert result.industry_peer_count == 8
E       AssertionError: assert 0 == 8
E        +  where 0 = ValuationResult(company_id=1, period_id=101, current_price=1000.0, expected_fair_value=None, margin_of_safety_pct=None...period_identity': 'NOT_VERIFIABLE', 'observation_date': 'NOT_PROVIDED', 'publication_availability': 'NOT_PROVIDED'}}}}).industry_peer_count

src\tests\test_stage7_valuation.py:829: AssertionError
______________________________ test_p4_peer_count_above_minimum_and_median_provenance ______________________________

    def test_p4_peer_count_above_minimum_and_median_provenance():
        values = [5.0, 6.0, 6.0, 7.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0]
        result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            industry_forward_pe_values=values,
        )
        from statistics import median

>       assert result.industry_peer_count == 10
E       AssertionError: assert 0 == 10
E        +  where 0 = ValuationResult(company_id=1, period_id=101, current_price=1000.0, expected_fair_value=None, margin_of_safety_pct=None...period_identity': 'NOT_VERIFIABLE', 'observation_date': 'NOT_PROVIDED', 'publication_availability': 'NOT_PROVIDED'}}}}).industry_peer_count

src\tests\test_stage7_valuation.py:843: AssertionError
____________________________________ test_p4_peer_count_filters_invalid_values _____________________________________

    def test_p4_peer_count_filters_invalid_values():
        import math

        engine = ValuationEngine()
        polluted = [6.0] * 8 + [float("nan"), float("inf"), -float("inf"), None, 0.0, -3.0]
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            industry_forward_pe_values=polluted,
        )
        # Only the 8 finite positive values count in the informational industry
        # count and median; these values do not select an active Target P/E.
>       assert result.industry_peer_count == 8
E       AssertionError: assert 0 == 8
E        +  where 0 = ValuationResult(company_id=1, period_id=101, current_price=1000.0, expected_fair_value=None, margin_of_safety_pct=None...period_identity': 'NOT_VERIFIABLE', 'observation_date': 'NOT_PROVIDED', 'publication_availability': 'NOT_PROVIDED'}}}}).industry_peer_count

src\tests\test_stage7_valuation.py:860: AssertionError
____________________________ test_p4_peer_count_empty_data_reports_zero_and_falls_back _____________________________

    def test_p4_peer_count_empty_data_reports_zero_and_falls_back():
        engine = ValuationEngine()
        for peers in (None, [], [None, float("nan"), 0.0, -1.0]):
            result = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
                historical_pe_values=[7.0],
                industry_forward_pe_values=peers,
            )
            assert result.industry_peer_count == 0
            assert result.industry_forward_pe_median is None
>           assert result.target_pe_source == "HISTORICAL_MEDIAN_PE"
E           AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
E
E             - HISTORICAL_MEDIAN_PE
E             + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:876: AssertionError
____________________________________ test_p4_industry_ttm_is_informational_only ____________________________________

    def test_p4_industry_ttm_is_informational_only():
        result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            industry_forward_pe_values=[6.0] * 7,
            industry_ttm_pe_values=[5.0, 6.0, 7.0],
        )
>       assert result.industry_peer_count == 7
E       AssertionError: assert 0 == 7
E        +  where 0 = ValuationResult(company_id=1, period_id=101, current_price=1000.0, expected_fair_value=None, margin_of_safety_pct=None...period_identity': 'NOT_VERIFIABLE', 'observation_date': 'NOT_PROVIDED', 'publication_availability': 'NOT_PROVIDED'}}}}).industry_peer_count

src\tests\test_stage7_valuation.py:885: AssertionError
___________________________________ test_p5_nonfinite_price_yields_null_outputs ____________________________________

    def test_p5_nonfinite_price_yields_null_outputs():
        engine = ValuationEngine()
        for price in (float("nan"), float("inf"), -float("inf"), None):
            result = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", price, make_forecast(),
                historical_pe_values=[7.0],
            )
            for scenario in result.scenarios.values():
                assert scenario.forward_pe is None
                assert scenario.upside_downside_pct is None
            assert result.margin_of_safety_pct is None
            assert result.valuation_status == "INSUFFICIENT_DATA"
            # Fair value (EPS x target P/E) needs no price and stays valid.
>           assert result.scenarios["base"].fair_value == 1260.0
E           AssertionError: assert None == 1260.0
E            +  where None = ScenarioValuation(scenario_name='base', target_pe=None, eps_forecast=180.0, forward_pe=None, fair_value=None, upside_downside_pct=None, probability=0.6, flags=[]).fair_value

src\tests\test_stage7_valuation.py:935: AssertionError
_______________________________ test_p5_undated_benchmark_series_carry_no_provenance _______________________________

    def test_p5_undated_benchmark_series_carry_no_provenance():
        from datetime import datetime

        # Stage 7 V1 benchmark inputs are plain floats: no observation dates,
        # publication timestamps, report versions, or per-value cutoff metadata
        # cross the boundary. The engine records medians and the forward-only
        # peer count plus a passthrough cutoff; it cannot verify PIT validity
        # of the series itself. valuation_date/market_price_date are echoed,
        # never cross-checked against the cutoff (reported contract limitation).
        result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=[6.5, 7.0, 8.0],
            industry_forward_pe_values=[6.0] * 8,
            valuation_date=datetime(2026, 6, 1),
            market_price_date=datetime(2026, 6, 1),
            data_cutoff_datetime=datetime(2026, 1, 1),
        )
>       assert result.historical_median_pe == 7.0
E       AssertionError: assert None == 7.0
E        +  where None = ValuationResult(company_id=1, period_id=101, current_price=1000.0, expected_fair_value=None, margin_of_safety_pct=None...period_identity': 'NOT_VERIFIABLE', 'observation_date': 'NOT_PROVIDED', 'publication_availability': 'NOT_PROVIDED'}}}}).historical_median_pe

src\tests\test_stage7_valuation.py:1124: AssertionError
___________________________________ test_p6_production_path_real_stage5_forecast ___________________________________

    def test_p6_production_path_real_stage5_forecast():
        import math

        from src.forecast.schema import CompanyForecastResult

        forecast = _p6_production_forecast()
        assert isinstance(forecast, CompanyForecastResult)
        eps_values = (
            forecast.scenario_forecasts.bear.eps,
            forecast.scenario_forecasts.base.eps,
            forecast.scenario_forecasts.bull.eps,
        )
        assert all(v is not None and math.isfinite(v) and v > 0 for v in eps_values)
        result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, forecast,
            historical_pe_values=[6.5, 7.0, 8.0],
            forecast_reliability_score=80.0,
        )
>       assert result.target_pe_source == "HISTORICAL_MEDIAN_PE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
E
E         - HISTORICAL_MEDIAN_PE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:1185: AssertionError
_______________________________________ test_p6_cutoff_pit_limitation_pinned _______________________________________

    def test_p6_cutoff_pit_limitation_pinned():
        # V1 limitation re-asserted (P5 blocker stands): a valuation_date later
        # than data_cutoff_datetime is accepted without rejection or flag.
        # This pins the strongest valid boundary; genuine cross-validation
        # needs the contract decision recorded in the P5 report.
        from datetime import datetime

        engine = ValuationEngine()
        late = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=[7.0],
            valuation_date=datetime(2026, 6, 1),
            market_price_date=datetime(2026, 6, 1),
            data_cutoff_datetime=datetime(2026, 1, 1),
        )
>       assert late.valuation_status == "ATTRACTIVE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'ATTRACTIVE'
E
E         - ATTRACTIVE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:1210: AssertionError
___________________________ test_p6_scenario_ordering_flag_and_probability_normalization ___________________________

    def test_p6_scenario_ordering_flag_and_probability_normalization():
        import math

        engine = ValuationEngine()
        inverted = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0,
            make_forecast(300.0, 180.0, 100.0), historical_pe_values=[7.0],
        )
>       assert "SCENARIO_ORDER_WARNING" in inverted.valuation_risk_flags
E       AssertionError: assert 'SCENARIO_ORDER_WARNING' in ['CRITICAL:INSUFFICIENT_BENCHMARK_DATA']
E        +  where ['CRITICAL:INSUFFICIENT_BENCHMARK_DATA'] = ValuationResult(company_id=1, period_id=101, current_price=1000.0, expected_fair_value=None, margin_of_safety_pct=None...period_identity': 'NOT_VERIFIABLE', 'observation_date': 'NOT_PROVIDED', 'publication_availability': 'NOT_PROVIDED'}}}}).valuation_risk_flags

src\tests\test_stage7_valuation.py:1242: AssertionError
___________________________________ test_p6_regression_prior_behavior_preserved ____________________________________

    def test_p6_regression_prior_behavior_preserved():
        engine = ValuationEngine()
        base_case = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=85.0, historical_pe_values=[6.5, 7.0, 8.0],
            probability_confidence=90.0,
        )
        # Golden values pinned by the baseline report and P2-P5 runs.
>       assert base_case.scenarios["bear"].fair_value == 1050.0
E       AssertionError: assert None == 1050.0
E        +  where None = ScenarioValuation(scenario_name='bear', target_pe=None, eps_forecast=150.0, forward_pe=6.6667, fair_value=None, upside_downside_pct=None, probability=0.2, flags=[]).fair_value

src\tests\test_stage7_valuation.py:1326: AssertionError
__________________________ test_p10_expensive_base_upside_parameterized_outputs_unchanged __________________________

    def test_p10_expensive_base_upside_parameterized_outputs_unchanged():
        import dataclasses
        import hashlib
        import json

        from src.valuation.parameters import VALUATION_THRESHOLDS

        # Spec section 35 requires the Expensive base-upside cutoff to be a stored
        # versioned parameter; the engine must consume that key (value 0.0 preserves
        # the pre-change '< 0.0' comparison exactly).
        assert VALUATION_THRESHOLDS["expensive_base_upside"] == 0.0
        engine = ValuationEngine()
        golden = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=85.0, historical_pe_values=[6.5, 7.0, 8.0],
            probability_confidence=90.0,
        )
>       assert golden.scenarios["bear"].fair_value == 1050.0
E       AssertionError: assert None == 1050.0
E        +  where None = ScenarioValuation(scenario_name='bear', target_pe=None, eps_forecast=150.0, forward_pe=6.6667, fair_value=None, upside_downside_pct=None, probability=0.2, flags=[]).fair_value

src\tests\test_stage7_valuation.py:1367: AssertionError
________________ test_p10_expensive_threshold_uses_immutable_genesis_snapshot_after_module_mutation ________________

    def test_p10_expensive_threshold_uses_immutable_genesis_snapshot_after_module_mutation():
        from src.valuation import parameters as valuation_parameters

        engine = ValuationEngine()
        original = valuation_parameters.VALUATION_THRESHOLDS["expensive_base_upside"]
        try:
            valuation_parameters.VALUATION_THRESHOLDS["expensive_base_upside"] = -50.0
            stable = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0, make_forecast(70.0, 140.0, 150.0),
                forecast_reliability_score=85.0, historical_pe_values=[7.0],
            )
            # The import-time Genesis snapshot is immutable: mutating a live module
            # dictionary must not change the parameter set consumed by valuation.
>           assert stable.scenarios["base"].upside_downside_pct == -2.0
E           AssertionError: assert None == -2.0
E            +  where None = ScenarioValuation(scenario_name='base', target_pe=None, eps_forecast=140.0, forward_pe=7.1429, fair_value=None, upside_downside_pct=None, probability=0.6, flags=[]).upside_downside_pct

src\tests\test_stage7_valuation.py:1417: AssertionError
____________________________ test_p12_calculation_timestamp_utc_aware_and_deterministic ____________________________

    def test_p12_calculation_timestamp_utc_aware_and_deterministic():
        import dataclasses

        engine = ValuationEngine()
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=85.0, historical_pe_values=[6.5, 7.0, 8.0],
            probability_confidence=90.0,
        )
        # Timezone-aware UTC construction (no naive datetime.utcnow()).
        assert result.calculation_timestamp.tzinfo is not None
        assert result.calculation_timestamp.utcoffset() == timezone.utc.utcoffset(None)
        # Deterministic behavior unchanged apart from the wall-clock timestamp.
        second = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=85.0, historical_pe_values=[6.5, 7.0, 8.0],
            probability_confidence=90.0,
        )
        first_dict = dataclasses.asdict(result)
        second_dict = dataclasses.asdict(second)
        first_dict.pop("calculation_timestamp")
        second_dict.pop("calculation_timestamp")
        assert first_dict == second_dict
        # Golden outputs pinned by prior runs are unaffected.
>       assert result.scenarios["base"].fair_value == 1260.0
E       AssertionError: assert None == 1260.0
E        +  where None = ScenarioValuation(scenario_name='base', target_pe=None, eps_forecast=180.0, forward_pe=5.5556, fair_value=None, upside_downside_pct=None, probability=0.6, flags=[]).fair_value

src\tests\test_stage7_valuation.py:1461: AssertionError
__________________________________ test_p32_input_ref_at_cutoff_boundary_accepted __________________________________

    def test_p32_input_ref_at_cutoff_boundary_accepted():
        engine = ValuationEngine()
        result = engine.calculate_valuation(
            **_p32_kwargs(forecast_input_refs=[_p32_ref(datetime(2026, 1, 1))])
        )
>       assert result.expected_fair_value == 1260.0
E       AssertionError: assert None == 1260.0
E        +  where None = ValuationResult(company_id=1, period_id=101, current_price=1000.0, expected_fair_value=None, margin_of_safety_pct=None...period_identity': 'NOT_VERIFIABLE', 'observation_date': 'NOT_PROVIDED', 'publication_availability': 'NOT_PROVIDED'}}}}).expected_fair_value

src\tests\test_stage7_valuation.py:1547: AssertionError
________________ test_p32_input_refs_absent_preserves_legacy_path_but_marks_provenance_unverifiable ________________

    def test_p32_input_refs_absent_preserves_legacy_path_but_marks_provenance_unverifiable():
        engine = ValuationEngine()
        result = engine.calculate_valuation(**_p32_kwargs(forecast_input_refs=None))
>       assert result.valuation_status == "ATTRACTIVE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'ATTRACTIVE'
E
E         - ATTRACTIVE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:1595: AssertionError
______________________ test_p35_default_path_keeps_fixed_genesis_when_module_constants_change ______________________

    def test_p35_default_path_keeps_fixed_genesis_when_module_constants_change():
        from src.valuation import parameters as params

        original = params.VALUATION_THRESHOLDS["expensive_base_upside"]
        try:
            params.VALUATION_THRESHOLDS["expensive_base_upside"] = -50.0
            mutated = _p35_call()
>           assert mutated.valuation_status == "EXPENSIVE"
E           AssertionError: assert 'INSUFFICIENT_DATA' == 'EXPENSIVE'
E
E             - EXPENSIVE
E             + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:1904: AssertionError
________________________ test_p35_as_of_selection_governs_calculation_and_snapshot_matches _________________________

    def test_p35_as_of_selection_governs_calculation_and_snapshot_matches():
        v1 = _p35_version("TEST/V1", datetime(2025, 1, 1))
        v2 = _p35_version(
            "TEST/V2", datetime(2026, 1, 1),
            overrides={"VALUATION_THRESHOLDS.expensive_base_upside": -50.0, "MODEL_VERSION": "TEST_MODEL_V2"},
        )
        registry = _p35_registry(v1, v2)
        # D9: the effective data cutoff (not a separate as-of) governs selection.
        historical = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2025, 6, 1))
        current = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2026, 6, 1))
        # The selected set changes the classification (parameter genuinely consumed).
>       assert historical.valuation_status == "EXPENSIVE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'EXPENSIVE'
E
E         - EXPENSIVE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:1945: AssertionError
_________________________ test_p35_selected_set_governs_peers_alerts_and_scenario_weights __________________________

    def test_p35_selected_set_governs_peers_alerts_and_scenario_weights():
        from datetime import datetime as dt

        kwargs = dict(
            forecast_result=make_forecast(),
            forecast_reliability_score=50.0,
            industry_forward_pe_values=[10.0, 10.0, 10.0],
            historical_pe_values=[7.0],
        )
        default = _p35_call(**kwargs)
>       assert default.target_pe_source == "HISTORICAL_MEDIAN_PE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
E
E         - HISTORICAL_MEDIAN_PE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:1975: AssertionError
__________________________ test_p35_isolation_from_global_mutation_and_snapshot_aliasing ___________________________

    def test_p35_isolation_from_global_mutation_and_snapshot_aliasing():
        import dataclasses

        from src.valuation import parameters as params
        from src.valuation.parameters import consume_parameter_set, live_genesis_parameter_set

        v2 = _p35_version("TEST/V2", datetime(2026, 1, 1))
        kwargs = dict(parameter_registry=_p35_registry(v2), data_cutoff_datetime=datetime(2026, 6, 1))
        before = _p35_call(**kwargs)
        original = params.VALUATION_THRESHOLDS["expensive_base_upside"]
        try:
            params.VALUATION_THRESHOLDS["expensive_base_upside"] = -50.0
            after = _p35_call(**kwargs)
        finally:
            params.VALUATION_THRESHOLDS["expensive_base_upside"] = original
        # as-of mode reads only the selected set: global mutation cannot leak in.
>       assert after.valuation_status == before.valuation_status == "EXPENSIVE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'EXPENSIVE'
E
E         - EXPENSIVE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:2054: AssertionError
__________________________ test_d9_effective_cutoff_governs_selection_not_valuation_date ___________________________

    def test_d9_effective_cutoff_governs_selection_not_valuation_date():
        registry = _d9_registry()
        # Explicit cutoff 2025-06 selects V1 even though valuation_date is later.
        early = _p35_call(
            parameter_registry=registry,
            data_cutoff_datetime=datetime(2025, 6, 1),
            valuation_date=datetime(2026, 6, 1),
        )
        selection = early.metadata["parameter_selection"]
        assert early.metadata["parameter_set_version"] == "TEST/V1"
>       assert early.valuation_status == "EXPENSIVE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'EXPENSIVE'
E
E         - EXPENSIVE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:2126: AssertionError
________________________ test_d9_legacy_path_stays_backward_compatible_and_never_claims_pit ________________________

    def test_d9_legacy_path_stays_backward_compatible_and_never_claims_pit():
        # Even with an explicit, very old cutoff the legacy path keeps working on
        # the fixed Genesis snapshot and must not claim historical validity.
        result = _p35_call(data_cutoff_datetime=datetime(2020, 1, 1), valuation_date=datetime(2020, 1, 1))
        selection = result.metadata["parameter_selection"]
>       assert result.valuation_status == "EXPENSIVE"
E       AssertionError: assert 'INSUFFICIENT_DATA' == 'EXPENSIVE'
E
E         - EXPENSIVE
E         + INSUFFICIENT_DATA

src\tests\test_stage7_valuation.py:2260: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_stage7_valuation.py::test_jalali_service_uses_selected_price_and_preserves_provenance - AssertionError: assert None == 1260.0
FAILED src/tests/test_stage7_valuation.py::test_valuation_engine_forward_pe_and_expected_fair_value - AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
FAILED src/tests/test_stage7_valuation.py::test_industry_forward_pe_never_selects_target_pe - AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
FAILED src/tests/test_stage7_valuation.py::test_industry_ttm_never_selects_target_pe - AssertionError: assert None == 6.0
FAILED src/tests/test_stage7_valuation.py::test_industry_inputs_cannot_change_target_or_relative_assessment - AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
FAILED src/tests/test_stage7_valuation.py::test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded - AssertionError: assert None == 6.3
FAILED src/tests/test_stage7_valuation.py::test_alerts_include_severity_and_driver_focus - assert False
FAILED src/tests/test_stage7_valuation.py::test_p2_sensitivity_drivers_present_and_bounded - AssertionError: assert None is not None
FAILED src/tests/test_stage7_valuation.py::test_p2_alert_high_dispersion_threshold_boundaries - assert None is not None
FAILED src/tests/test_stage7_valuation.py::test_p2_alert_divergence_ratios_boundaries - assert False
FAILED src/tests/test_stage7_valuation.py::test_v1_sector_examples_use_only_eps_and_target_pe_drivers - AssertionError: assert set() == {'EPS', 'TARGET_PE'}
FAILED src/tests/test_stage7_valuation.py::test_v1_uses_stage5_eps_without_recalculating_from_net_profit - assert [None, None, None] == [1050.0, 1260.0, 1470.0]
FAILED src/tests/test_stage7_valuation.py::test_v1_defers_undefined_flip_dependence_and_assumption_alerts - AssertionError: assert 'INSUFFICIENT_DATA' == 'ATTRACTIVE'
FAILED src/tests/test_stage7_valuation.py::test_p3_sensitivity_recomputes_from_valuation_identity - AssertionError: assert None is not None
FAILED src/tests/test_stage7_valuation.py::test_p3_zero_and_negative_price_guarded - AssertionError: assert None == 1260.0
FAILED src/tests/test_stage7_valuation.py::test_p3_nonfinite_benchmark_series_filtered - AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
FAILED src/tests/test_stage7_valuation.py::test_p3_flip_dependence_alerts_remain_explicitly_unresolved - AssertionError: assert 'INSUFFICIENT_DATA' == 'ATTRACTIVE'
FAILED src/tests/test_stage7_valuation.py::test_p4_peer_count_below_minimum_falls_back - AssertionError: assert 0 == 7
FAILED src/tests/test_stage7_valuation.py::test_p4_peer_count_at_minimum_is_informational_only - AssertionError: assert 0 == 8
FAILED src/tests/test_stage7_valuation.py::test_p4_peer_count_above_minimum_and_median_provenance - AssertionError: assert 0 == 10
FAILED src/tests/test_stage7_valuation.py::test_p4_peer_count_filters_invalid_values - AssertionError: assert 0 == 8
FAILED src/tests/test_stage7_valuation.py::test_p4_peer_count_empty_data_reports_zero_and_falls_back - AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
FAILED src/tests/test_stage7_valuation.py::test_p4_industry_ttm_is_informational_only - AssertionError: assert 0 == 7
FAILED src/tests/test_stage7_valuation.py::test_p5_nonfinite_price_yields_null_outputs - AssertionError: assert None == 1260.0
FAILED src/tests/test_stage7_valuation.py::test_p5_undated_benchmark_series_carry_no_provenance - AssertionError: assert None == 7.0
FAILED src/tests/test_stage7_valuation.py::test_p6_production_path_real_stage5_forecast - AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
FAILED src/tests/test_stage7_valuation.py::test_p6_cutoff_pit_limitation_pinned - AssertionError: assert 'INSUFFICIENT_DATA' == 'ATTRACTIVE'
FAILED src/tests/test_stage7_valuation.py::test_p6_scenario_ordering_flag_and_probability_normalization - AssertionError: assert 'SCENARIO_ORDER_WARNING' in ['CRITICAL:INSUFFICIENT_BENCHMARK_DATA']
FAILED src/tests/test_stage7_valuation.py::test_p6_regression_prior_behavior_preserved - AssertionError: assert None == 1050.0
FAILED src/tests/test_stage7_valuation.py::test_p10_expensive_base_upside_parameterized_outputs_unchanged - AssertionError: assert None == 1050.0
FAILED src/tests/test_stage7_valuation.py::test_p10_expensive_threshold_uses_immutable_genesis_snapshot_after_module_mutation - AssertionError: assert None == -2.0
FAILED src/tests/test_stage7_valuation.py::test_p12_calculation_timestamp_utc_aware_and_deterministic - AssertionError: assert None == 1260.0
FAILED src/tests/test_stage7_valuation.py::test_p32_input_ref_at_cutoff_boundary_accepted - AssertionError: assert None == 1260.0
FAILED src/tests/test_stage7_valuation.py::test_p32_input_refs_absent_preserves_legacy_path_but_marks_provenance_unverifiable - AssertionError: assert 'INSUFFICIENT_DATA' == 'ATTRACTIVE'
FAILED src/tests/test_stage7_valuation.py::test_p35_default_path_keeps_fixed_genesis_when_module_constants_change - AssertionError: assert 'INSUFFICIENT_DATA' == 'EXPENSIVE'
FAILED src/tests/test_stage7_valuation.py::test_p35_as_of_selection_governs_calculation_and_snapshot_matches - AssertionError: assert 'INSUFFICIENT_DATA' == 'EXPENSIVE'
FAILED src/tests/test_stage7_valuation.py::test_p35_selected_set_governs_peers_alerts_and_scenario_weights - AssertionError: assert 'INSUFFICIENT_DATA' == 'HISTORICAL_MEDIAN_PE'
FAILED src/tests/test_stage7_valuation.py::test_p35_isolation_from_global_mutation_and_snapshot_aliasing - AssertionError: assert 'INSUFFICIENT_DATA' == 'EXPENSIVE'
FAILED src/tests/test_stage7_valuation.py::test_d9_effective_cutoff_governs_selection_not_valuation_date - AssertionError: assert 'INSUFFICIENT_DATA' == 'EXPENSIVE'
FAILED src/tests/test_stage7_valuation.py::test_d9_legacy_path_stays_backward_compatible_and_never_claims_pit - AssertionError: assert 'INSUFFICIENT_DATA' == 'EXPENSIVE'
40 failed, 88 passed in 3.43s

---

## تحلیل و disposition گزارش ۴۰ شکست — Batch S7-TEST-REFACTOR-066 — 2026-12-11

گزارش pytest بالا، اجرای پیش از بازآرایی آزمون‌هاست و نباید به‌عنوان نتیجه نسخه فعلی خوانده شود. ریشه مشترک شکست‌ها حذف مصرف P/Eهای عددی فاقد provenance از مسیر production بود؛ در نتیجه آزمون‌های قدیمی هم‌زمان دو چیز را می‌سنجیدند: (الف) رفتار downstream محاسبات/پارامتر/هشدار، و (ب) انتخاب Historical P/E از ورودی عددی که اکنون غیرمجاز است.

Disposition در src/tests/test_stage7_valuation.py:

- ۲۸ آزمون downstream از selector واقعی جدا شده‌اند و از seam صرفاً تستی با TEST_ONLY_TARGET_PE استفاده می‌کنند. این seam فقط محاسبات downstream را ایزوله می‌کند و هیچ صلاحیت منبعی یا PIT به ورودی نمی‌دهد.
- آزمون‌های Historical/Industry و P4/P5 به fail-closed و افشای audit-only تغییر کرده‌اند؛ median و peer count از آرایه‌های عددی دیگر به‌عنوان آمار معتبر مطالبه نمی‌شوند.
- آزمون Jalali قیمت بازار را مستقل از benchmark می‌سنجد و نبود Target مجاز را با INSUFFICIENT_DATA می‌پذیرد.
- تست‌های محاسبه، Scenario، Sensitivity، هشدارهای مبتنی بر Target، Parameter Registry و D9 همچنان assertionهای محتوایی دارند؛ حذف، skip یا xfail نشده‌اند.

این disposition، اصلاح کد production نیست و خلأ OA1.2/OA1.5 را نمی‌بندد. هیچ آزمون پس از این تغییر اجرا نشده است؛ خروجی تازه مالک باید در انتهای این فایل ثبت شود و نتیجه گزارش قدیمی با آن جایگزین نشود. Task status و dashboard عمداً دست‌نخورده‌اند.
