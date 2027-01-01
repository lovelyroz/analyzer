from datetime import datetime, timezone
from decimal import Decimal

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from src.forecast.schema import CompanyForecastResult, ForecastInputRef, ScenarioForecastResult, SingleForecastChain
from src.forecast.engine import ForecastEngine
from src.core.database import Base
from src.models.entity import Company, Industry
from src.models.market import MarketDaily
from src.valuation.engine import (
    HistoricalPEObservationContractError,
    UnsupportedHistoricalPEInputError,
    ValuationEngine,
)
from src.valuation.models import calculate_forward_pe, calculate_forward_pe_fair_value, calculate_margin_of_safety
from src.valuation.service import MarketPriceUnavailableError, calculate_valuation_as_of_jalali


@pytest.fixture
def market_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        industry = Industry(industry_code="PETROCHEMICAL", industry_name="Petrochemical")
        session.add(industry)
        session.flush()
        company = Company(ticker="TEST", company_name="Test", industry_id=industry.industry_id)
        session.add(company)
        session.flush()
        yield session, company.company_id
    engine.dispose()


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
        session, company_id, 101, make_forecast(), (1405, 2, 11)
    )

    assert result.current_price == 1000.0
    assert result.market_price_jalali_date == (1405, 2, 10)
    assert result.scenarios["base"].forward_pe == round(1000.0 / 180.0, 4)
    assert result.scenarios["base"].fair_value is None
    assert result.expected_fair_value is None
    assert result.valuation_status == "INSUFFICIENT_DATA"
    assert result.market_price_date is None
    assert result.metadata["market_price_observation"] == {
        "calendar": "JALALI",
        "as_of_jalali_date": (1405, 2, 11),
        "source_jalali_date": (1405, 2, 10),
        "price": "1000.00",
        "price_basis": "ADJUSTED_CLOSE",
        "source": "CSV_PROVIDER",
        "market_data_id": 1,
        "date_alert": "WARNING:MARKET_PRICE_DATE_MISMATCH:SELECTED=1405-02-10:ANALYSIS=1405-02-11",
    }
    assert "WARNING:MARKET_PRICE_DATE_MISMATCH:SELECTED=1405-02-10:ANALYSIS=1405-02-11" in result.alerts


def test_jalali_service_selects_latest_eligible_price_and_reports_actual_date(market_session):
    session, company_id = market_session
    session.add_all([
        MarketDaily(
            company_id=company_id,
            jalali_year=1405,
            jalali_month=2,
            jalali_day=9,
            close_price=Decimal("800.00"),
        ),
        MarketDaily(
            company_id=company_id,
            jalali_year=1405,
            jalali_month=2,
            jalali_day=10,
            close_price=Decimal("990.00"),
            adjusted_close=Decimal("1000.00"),
            source="CSV_PROVIDER",
        ),
        MarketDaily(
            company_id=company_id,
            jalali_year=1405,
            jalali_month=2,
            jalali_day=12,
            close_price=Decimal("9000.00"),
        ),
    ])
    session.flush()

    result = calculate_valuation_as_of_jalali(
        session, company_id, 101, make_forecast(), (1405, 2, 11)
    )

    observation = result.metadata["market_price_observation"]
    assert result.current_price == 1000.0
    assert observation["source_jalali_date"] == (1405, 2, 10)
    assert observation["price_basis"] == "ADJUSTED_CLOSE"
    assert observation["date_alert"] == (
        "WARNING:MARKET_PRICE_DATE_MISMATCH:SELECTED=1405-02-10:ANALYSIS=1405-02-11"
    )


def test_jalali_service_does_not_alert_for_same_day_price(market_session):
    session, company_id = market_session
    session.add(MarketDaily(
        company_id=company_id,
        jalali_year=1405,
        jalali_month=2,
        jalali_day=11,
        close_price=Decimal("1000.00"),
    ))
    session.flush()

    result = calculate_valuation_as_of_jalali(
        session, company_id, 101, make_forecast(), (1405, 2, 11)
    )

    observation = result.metadata["market_price_observation"]
    assert result.market_price_jalali_date == (1405, 2, 11)
    assert observation["source_jalali_date"] == observation["as_of_jalali_date"]
    assert "date_alert" not in observation
    assert not any(alert.startswith("WARNING:MARKET_PRICE_DATE_MISMATCH:") for alert in result.alerts)


def test_jalali_service_routes_historical_pe_to_engine_boundary(market_session):
    session, company_id = market_session
    session.add(MarketDaily(
        company_id=company_id,
        jalali_year=1405,
        jalali_month=2,
        jalali_day=10,
        adjusted_close=Decimal("1000.00"),
    ))
    session.flush()

    with pytest.raises(UnsupportedHistoricalPEInputError, match="historical_pe_values is unsupported"):
        calculate_valuation_as_of_jalali(
            session,
            company_id,
            101,
            make_forecast(company_id=company_id),
            (1405, 2, 11),
            historical_pe_values=[None],
        )


def _service_historical_envelope(company_id, **overrides):
    envelope = {
        "kind": "TTM",
        "company_id": company_id,
        "financial_period_id": 101,
        "financial_period_ref": "synthetic-service-period",
        "financial_period_end_jalali": [1404, 9, 30],
        "market_observation_date_jalali": [1404, 10, 2],
        "eps_source_ref": "synthetic-service-eps",
        "market_source_ref": "synthetic-service-market",
        "source_version_ref": "synthetic-service-version",
        "source_revision_ref": "synthetic-service-revision",
        "eps_publication_at": "2025-12-01T10:00:00Z",
        "eps_available_at": "2025-12-01T10:30:00Z",
        "market_publication_at": "2025-12-02T09:00:00Z",
        "market_available_at": "2025-12-02T09:15:00Z",
        "analysis_cutoff": "2026-01-01T00:00:00Z",
    }
    envelope.update(overrides)
    return envelope


def test_jalali_service_binds_historical_envelope_to_period_and_cutoff(market_session):
    session, company_id = market_session
    session.add(MarketDaily(
        company_id=company_id,
        jalali_year=1405,
        jalali_month=2,
        jalali_day=10,
        adjusted_close=Decimal("1000.00"),
    ))
    session.flush()
    forecast = make_forecast(company_id=company_id)
    envelope = _service_historical_envelope(company_id)

    with pytest.raises(HistoricalPEObservationContractError, match="financial_period_id.*valuation period_id"):
        calculate_valuation_as_of_jalali(
            session, company_id, 101, forecast, (1405, 2, 11),
            historical_pe_observation_envelopes=[dict(envelope, financial_period_id=102)],
        )
    with pytest.raises(HistoricalPEObservationContractError, match="analysis_cutoff.*effective valuation request"):
        calculate_valuation_as_of_jalali(
            session, company_id, 101, forecast, (1405, 2, 11),
            historical_pe_observation_envelopes=[dict(envelope, analysis_cutoff="2025-12-31T23:59:59Z")],
        )

    result = calculate_valuation_as_of_jalali(
        session, company_id, 101, forecast, (1405, 2, 11),
        historical_pe_observation_envelopes=[envelope],
    )
    provenance = result.metadata["historical_pe_observation_provenance"]
    assert provenance["status"] == "STRUCTURALLY_VALIDATED_REQUEST_BOUND_NOT_AUTHENTICATED"
    assert provenance["financial_period_id"] == 101
    assert provenance["analysis_cutoff"] == "2026-01-01T00:00:00+00:00"
    assert provenance["valuation_eligible"] is False
    assert result.target_pe_source == "INSUFFICIENT_DATA"


def test_jalali_service_fails_closed_without_eligible_observation(market_session):
    session, company_id = market_session
    with pytest.raises(MarketPriceUnavailableError):
        calculate_valuation_as_of_jalali(
            session, company_id, 101, make_forecast(), (1405, 2, 11)
        )


def test_jalali_service_rejects_forecast_from_another_company(market_session):
    session, company_id = market_session
    with pytest.raises(ValueError, match="forecast company_id"):
        calculate_valuation_as_of_jalali(
            session, company_id, 101, make_forecast(company_id=company_id + 1), (1405, 2, 11)
        )


def make_forecast(eps_bear=150.0, eps_base=180.0, eps_bull=210.0, company_id=1, period_id=101):
    return CompanyForecastResult(
        company_id=company_id,
        forecast_period_id=period_id,
        data_cutoff_datetime=datetime(2026, 1, 1),
        industry_code="PETROCHEMICAL",
        scenario_forecasts=ScenarioForecastResult(
            bear=SingleForecastChain(1000.0, 200.0, eps_bear, eps_bear),
            base=SingleForecastChain(1200.0, 240.0, eps_base, eps_base),
            bull=SingleForecastChain(1400.0, 280.0, eps_bull, eps_bull),
        ),
        forecast_method="DRIVER_BASED",
        model_version="V1.0",
        calculation_timestamp=datetime(2026, 1, 1),
    )



def _install_test_only_target_pe(monkeypatch):
    """Inject a deterministic downstream-test dependency, never a production benchmark.

    These tests isolate scenario math, alerts, parameter consumption and metadata
    from the deliberately unavailable OA1.2/OA1.5 benchmark-selection contract.
    The selector is replaced only inside an individual test; public numeric P/E
    arrays remain ineligible and the production selector is tested separately.
    """
    monkeypatch.setattr(
        ValuationEngine,
        "_select_target_pe",
        staticmethod(lambda _historical: (7.0, "TEST_ONLY_TARGET_PE")),
    )

def test_valuation_models():
    assert calculate_forward_pe(100.0, 700.0) == 7.0
    assert calculate_forward_pe_fair_value(100.0, 7.0) == 700.0
    assert calculate_margin_of_safety(1200.0, 1000.0) == 20.0
    assert calculate_forward_pe_fair_value(-100.0, 7.0) is None
    assert calculate_forward_pe(0.0, 1000.0) is None


def test_valuation_models_return_none_when_finite_inputs_overflow():
    assert calculate_forward_pe(1e-308, 1e308) is None
    assert calculate_forward_pe_fair_value(1e308, 2.0) is None
    assert calculate_margin_of_safety(1e308, 1e-308) is None


@pytest.mark.parametrize("nav_per_share", [float("nan"), float("inf"), -float("inf")])
def test_nav_per_share_metadata_is_finite_or_none(nav_per_share):
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(), nav_per_share=nav_per_share
    )
    assert result.metadata["nav_per_share_received"] is None


def test_valuation_engine_forward_pe_and_expected_fair_value(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    result = ValuationEngine().calculate_valuation(
        company_id=1,
        period_id=101,
        industry_code="PETROCHEMICAL",
        current_price=1000.0,
        forecast_result=make_forecast(),
        forecast_reliability_score=85.0,
        probability_confidence=90.0,
    )

    assert result.target_pe_source == "TEST_ONLY_TARGET_PE"
    assert result.current_price == 1000.0
    assert result.scenarios["base"].target_pe == 7.0
    assert result.scenarios["bear"].target_pe == 7.0
    assert result.scenarios["bull"].target_pe == 7.0
    assert result.scenarios["base"].forward_pe == round(1000.0 / 180.0, 4)
    assert result.scenarios["bear"].fair_value == 1050.0
    assert result.scenarios["base"].fair_value == 1260.0
    assert result.scenarios["bull"].fair_value == 1470.0
    assert result.expected_fair_value == 1260.0
    assert result.margin_of_safety_pct == 26.0
    assert result.valuation_status == "ATTRACTIVE"
    assert abs(sum(s.probability for s in result.scenarios.values()) - 1.0) < 1e-9
    assert result.contract_version == "VALUATION_CONTRACT_V1"
    assert result.valuation_driver_ranking[:2] == ["EPS", "TARGET_PE"]
    assert set(result.driver_impact) == {"EPS", "TARGET_PE"}
    assert all(value >= 0 for value in result.review_priority.values())
    assert result.metadata["scenario_multiple_policy"]["mode"] == "NEUTRAL_BENCHMARK_MULTIPLE"
    assert result.metadata["scenario_multiple_policy"]["policy_version"] == "STAGE7_V1_EVIDENCE_BACKED"


@pytest.mark.parametrize(
    ("company_id", "period_id"),
    [(2, 101), (1, 102)],
)
def test_valuation_engine_rejects_forecast_identity_mismatch(company_id, period_id):
    with pytest.raises(ValueError, match="forecast .* does not match valuation"):
        ValuationEngine().calculate_valuation(
            company_id, period_id, "PETROCHEMICAL", 1000.0, make_forecast(),
        )


def test_industry_forward_pe_never_selects_target_pe():
    engine = ValuationEngine()
    result = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        industry_forward_pe_values=[6.0] * 8,
    )
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.scenarios["base"].target_pe is None
    assert result.industry_forward_pe_median is None
    assert result.industry_peer_count == 0
    assert result.metadata["benchmark_input_provenance"]["valuation_eligible"] is False
    assert result.metadata["benchmark_input_provenance"]["series"]["industry_forward_pe"]["valid_value_count"] == 8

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
    assert result.industry_ttm_pe_median is None
    assert result.industry_peer_count == 0
    assert result.metadata["benchmark_input_provenance"]["series"]["industry_ttm_pe"]["valid_value_count"] == 3


def test_industry_inputs_cannot_change_target_or_relative_assessment():
    engine = ValuationEngine()
    common = dict(
        company_id=1,
        period_id=101,
        industry_code="PETROCHEMICAL",
        current_price=900.0,
        forecast_result=make_forecast(90.0, 100.0, 110.0),
    )
    without_industry = engine.calculate_valuation(**common)
    with_industry = engine.calculate_valuation(
        **common,
        industry_forward_pe_values=[4.0] * 12,
        industry_ttm_pe_values=[20.0, 30.0],
    )

    assert with_industry.target_pe_source == without_industry.target_pe_source == "INSUFFICIENT_DATA"
    assert with_industry.scenarios["base"].target_pe is None
    assert without_industry.scenarios["base"].target_pe is None
    assert with_industry.industry_forward_pe_median is None
    assert with_industry.industry_ttm_pe_median is None
    assert with_industry.industry_peer_count == 0
    assert with_industry.scenarios["base"].target_pe == without_industry.scenarios["base"].target_pe
    assert with_industry.valuation_status == without_industry.valuation_status
    assert with_industry.alerts == without_industry.alerts
    assert not any("INDUSTRY" in alert for alert in with_industry.alerts)


def test_negative_eps_does_not_create_fake_pe_or_fair_value():
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(-50.0, -20.0, 10.0)
    )
    assert result.scenarios["bear"].forward_pe is None
    assert result.scenarios["bear"].fair_value is None
    assert "NEGATIVE_EPS" in result.scenarios["bear"].flags
    assert result.expected_fair_value is None
    assert result.valuation_status in {"NOT_APPLICABLE", "INSUFFICIENT_DATA"}
    assert "SIGN_CHANGE" in result.scenarios["bull"].flags


def test_reliability_does_not_change_forward_pe_or_fair_value():
    engine = ValuationEngine()
    low = engine.calculate_valuation(1, 101, "PETROCHEMICAL", 1000.0, make_forecast(), 20.0)
    high = engine.calculate_valuation(1, 101, "PETROCHEMICAL", 1000.0, make_forecast(), 90.0)
    assert low.scenarios["base"].forward_pe == high.scenarios["base"].forward_pe
    assert low.scenarios["base"].fair_value == high.scenarios["base"].fair_value
    assert low.expected_fair_value == high.expected_fair_value
    assert low.valuation_confidence < high.valuation_confidence


def test_direct_probability_adjustments_are_rejected_in_favor_of_family_evidence():
    with pytest.raises(ValueError, match="family-level probability_evidence"):
        ValuationEngine().calculate_valuation(
            1,
            101,
            "PETROCHEMICAL",
            1000.0,
            make_forecast(),
            forecast_reliability_score=25.0,
            probability_adjustments={"bear": 0.10, "bull": -0.05},
            probability_confidence=80.0,
        )


def test_probability_evidence_is_family_level_and_equal_weighted():
    evidence = {
        "FUNDAMENTAL_DIRECTION": {"bear": 0.1, "base": 0.3, "bull": 0.6},
        "FORECAST_DIRECTION": {"bear": 0.2, "base": 0.5, "bull": 0.3},
        "PROFITABILITY_ASSUMPTION_RISK": {"bear": 0.4, "base": 0.4, "bull": 0.2},
        "DATA_STRUCTURAL_RISK": {"bear": 0.5, "base": 0.3, "bull": 0.2},
    }
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(), probability_evidence=evidence
    )
    assert abs(sum(s.probability for s in result.scenarios.values()) - 1.0) < 1e-9
    meta = result.metadata["probability_evidence"]
    assert meta["mode"] == "FAMILY_LEVEL_EQUAL_WEIGHT"
    assert meta["family_count"] == 4
    assert meta["correlated_metric_protection"] == "ONE_DISTRIBUTION_PER_FAMILY"
    assert set(meta["families_used"]) == {
        "FUNDAMENTAL_DIRECTION",
        "FORECAST_DIRECTION",
        "PROFITABILITY_ASSUMPTION_RISK",
        "DATA_STRUCTURAL_RISK",
    }


def test_probability_evidence_rejects_unknown_or_incomplete_family_data():
    with pytest.raises(ValueError, match="Unknown probability evidence families"):
        ValuationEngine().calculate_valuation(
            1,
            101,
            "PETROCHEMICAL",
            1000.0,
            make_forecast(),
            probability_evidence={"OTHER": {"bear": 0.2, "base": 0.6, "bull": 0.2}},
        )

    with pytest.raises(ValueError, match="must provide bear/base/bull scores"):
        ValuationEngine().calculate_valuation(
            1,
            101,
            "PETROCHEMICAL",
            1000.0,
            make_forecast(),
            probability_evidence={"FUNDAMENTAL_DIRECTION": {"bear": 0.2, "base": 0.8}},
        )


def test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    result = ValuationEngine().calculate_valuation(
        1,
        101,
        "PETROCHEMICAL",
        1000.0,
        make_forecast(),
        scenario_pe_adjustments={"bear": -0.10, "base": 0.0, "bull": 0.10},
        scenario_pe_rationales={
            "bear": "Higher earnings and discount-rate risk reduces justified multiple.",
            "base": "The controlled test-fixture multiple is the neutral reference.",
            "bull": "Improved sustainable earnings quality supports a modest multiple premium.",
        },
    )
    assert result.scenarios["bear"].target_pe == 6.3
    assert result.scenarios["base"].target_pe == 7.0
    assert result.scenarios["bull"].target_pe == 7.7
    assert result.scenarios["bear"].fair_value == 945.0
    assert result.scenarios["bull"].fair_value == 1617.0
    assert result.metadata["scenario_multiple_policy"]["mode"] == "EXPLICIT_ECONOMIC_SCENARIO_ADJUSTMENT"
    assert result.metadata["scenario_multiple_policy"]["policy_version"] == "STAGE7_V1_EVIDENCE_BACKED"

    with pytest.raises(ValueError, match="Economic rationale required"):
        ValuationEngine().calculate_valuation(
            1,
            101,
            "PETROCHEMICAL",
            1000.0,
            make_forecast(),
            scenario_pe_adjustments={"bear": -0.10},
        )

    with pytest.raises(ValueError, match="exceeds V1 bound"):
        ValuationEngine().calculate_valuation(
            1,
            101,
            "PETROCHEMICAL",
            1000.0,
            make_forecast(),
            scenario_pe_adjustments={"bull": 0.25},
            scenario_pe_rationales={"bull": "Unsupported large adjustment."},
        )


def test_alerts_include_severity_and_driver_focus(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    result = ValuationEngine().calculate_valuation(
        1,
        101,
        "PETROCHEMICAL",
        1000.0,
        make_forecast(80.0, 180.0, 320.0),
        forecast_reliability_score=30.0,
        probability_confidence=50.0,
    )
    assert any(alert.startswith("WARNING:LOW_FORECAST_RELIABILITY") for alert in result.alerts)
    assert any(alert.startswith("INFO:TOP_DRIVER:") for alert in result.alerts)
    assert "HIGH_SCENARIO_DISPERSION" in result.valuation_risk_flags


# P2 additions: sensitivity and alert focused tests. Existing tests above untouched.
def test_p2_sensitivity_drivers_present_and_bounded(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    from src.valuation.parameters import SENSITIVITY_PERTURBATION

    assert SENSITIVITY_PERTURBATION == 0.10
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        forecast_reliability_score=85.0,
        probability_confidence=90.0,
    )
    assert result.scenarios["base"].fair_value is not None
    assert set(result.valuation_driver_ranking) == {"EPS", "TARGET_PE"}
    assert set(result.driver_impact) == {"EPS", "TARGET_PE"}
    assert set(result.driver_uncertainty) == {"EPS", "TARGET_PE"}
    assert set(result.review_priority) == {"EPS", "TARGET_PE"}
    assert abs(sum(result.driver_impact.values()) - 100.0) < 1e-6
    assert all(0.0 <= v <= 100.0 for v in result.driver_uncertainty.values())
    assert all(v >= 0 for v in result.review_priority.values())


def test_p2_sensitivity_missing_data_empty_drivers():
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0,
        make_forecast(-50.0, -20.0, 10.0),
    )
    assert result.scenarios["base"].fair_value is None
    assert result.valuation_driver_ranking == []
    assert result.driver_impact == {}
    assert result.driver_uncertainty == {}
    assert result.review_priority == {}


def test_p2_sensitivity_deterministic_repeated_runs():
    engine = ValuationEngine()
    kwargs = dict(
        company_id=1, period_id=101, industry_code="PETROCHEMICAL",
        current_price=1000.0, forecast_result=make_forecast(),
        forecast_reliability_score=70.0,
        probability_confidence=60.0, data_quality_score=80.0,
    )
    first = engine.calculate_valuation(**kwargs)
    second = engine.calculate_valuation(**kwargs)
    assert first.valuation_driver_ranking == second.valuation_driver_ranking
    assert first.driver_impact == second.driver_impact
    assert first.driver_uncertainty == second.driver_uncertainty
    assert first.review_priority == second.review_priority
    assert first.alerts == second.alerts
    assert first.valuation_status == second.valuation_status


def test_p2_alert_severity_levels_valid():
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(80.0, 180.0, 320.0),
        forecast_reliability_score=30.0,
        probability_confidence=50.0,
    )
    assert len(result.alerts) > 0
    allowed = {"INFO", "WATCH", "WARNING", "CRITICAL"}
    for alert in result.alerts:
        assert ":" in alert
        assert alert.split(":")[0] in allowed
    combined = " ".join(result.alerts + result.valuation_risk_flags)
    assert "BUY" not in combined
    assert "SELL" not in combined


def test_p2_alert_low_reliability_threshold_boundaries():
    from src.valuation.parameters import ALERT_THRESHOLDS

    assert ALERT_THRESHOLDS["low_forecast_reliability"] == 40.0
    engine = ValuationEngine()

    def run(reliability):
        kwargs = dict(company_id=1, period_id=101, industry_code="PETROCHEMICAL",
                      current_price=1000.0, forecast_result=make_forecast())
        if reliability is not None:
            kwargs["forecast_reliability_score"] = reliability
        return engine.calculate_valuation(**kwargs)

    below = run(39.9)
    assert any("LOW_FORECAST_RELIABILITY" in a for a in below.alerts)
    assert "LOW_FORECAST_RELIABILITY" in below.valuation_risk_flags
    at = run(40.0)
    assert not any("LOW_FORECAST_RELIABILITY" in a for a in at.alerts)
    assert "LOW_FORECAST_RELIABILITY" not in at.valuation_risk_flags
    above = run(40.1)
    assert not any("LOW_FORECAST_RELIABILITY" in a for a in above.alerts)
    missing = run(None)
    assert not any("LOW_FORECAST_RELIABILITY" in a for a in missing.alerts)
    again = run(39.9)
    assert again.alerts == below.alerts


def test_p2_alert_high_dispersion_threshold_boundaries(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    from src.valuation.parameters import ALERT_THRESHOLDS, RISK_THRESHOLDS

    assert ALERT_THRESHOLDS["high_scenario_dispersion"] == 0.50
    assert RISK_THRESHOLDS["high_scenario_dispersion"] == 0.50
    engine = ValuationEngine()

    def run(bear, base, bull):
        return engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0,
            make_forecast(bear, base, bull)
        )

    above = run(140.0, 200.0, 260.0)
    assert above.metadata["scenario_dispersion"] is not None
    assert above.metadata["scenario_dispersion"] > 0.50
    assert "HIGH_SCENARIO_DISPERSION" in above.valuation_risk_flags
    assert any("HIGH_SCENARIO_DISPERSION" in a for a in above.alerts)
    at = run(150.0, 200.0, 250.0)
    assert abs(at.metadata["scenario_dispersion"] - 0.50) < 1e-9
    assert "HIGH_SCENARIO_DISPERSION" not in at.valuation_risk_flags
    below = run(160.0, 200.0, 240.0)
    assert below.metadata["scenario_dispersion"] < 0.50
    assert not any("HIGH_SCENARIO_DISPERSION" in a for a in below.alerts)
    missing = run(-50.0, -20.0, 10.0)
    assert missing.metadata["scenario_dispersion"] is None
    assert not any("HIGH_SCENARIO_DISPERSION" in a for a in missing.alerts)
    assert run(140.0, 200.0, 260.0).alerts == above.alerts


def test_p2_alert_divergence_ratios_boundaries(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    from src.valuation.parameters import ALERT_THRESHOLDS

    assert ALERT_THRESHOLDS["benchmark_divergence_ratio"] == 1.50
    assert ALERT_THRESHOLDS["historical_divergence_ratio"] == 1.50
    assert ALERT_THRESHOLDS["industry_divergence_ratio"] == 1.50
    engine = ValuationEngine()
    above = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1050.0,
        make_forecast(90.0, 100.0, 110.0)
    )
    assert above.scenarios["base"].forward_pe == 10.5
    assert any("VALUATION_ABOVE_TARGET_PE" in a for a in above.alerts)
    just_below = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1049.0,
        make_forecast(90.0, 100.0, 110.0)
    )
    assert not any("VALUATION_ABOVE_TARGET_PE" in a for a in just_below.alerts)
    below_target = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 400.0,
        make_forecast(90.0, 100.0, 110.0)
    )
    assert any("VALUATION_BELOW_TARGET_PE" in a for a in below_target.alerts)
    industry = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 900.0,
        make_forecast(90.0, 100.0, 110.0),
        industry_forward_pe_values=[6.0] * 8,
    )
    assert industry.target_pe_source == "TEST_ONLY_TARGET_PE"
    assert not any("FORWARD_PE_ABOVE_INDUSTRY" in a for a in industry.alerts)
    missing = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0,
        make_forecast(-10.0, -5.0, 10.0)
    )
    assert missing.scenarios["base"].forward_pe is None
    assert not any("VALUATION_ABOVE_TARGET_PE" in a for a in missing.alerts)


def test_v1_sector_examples_use_only_eps_and_target_pe_drivers(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    engine = ValuationEngine()
    nonfin = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast()
    )
    bank = engine.calculate_valuation(
        1, 101, "BANK", 1000.0, make_forecast()
    )
    holding = engine.calculate_valuation(
        1, 101, "HOLDING", 1000.0, make_forecast(),
        forecast_reliability_score=80.0,
        nav_per_share=500.0,
    )
    for result in (nonfin, bank, holding):
        assert set(result.valuation_driver_ranking) == {"EPS", "TARGET_PE"}
        assert set(result.driver_impact) == {"EPS", "TARGET_PE"}
        assert result.scenarios["base"].fair_value == 1260.0
        assert result.metadata["benchmark_input_provenance"]["point_in_time_claim"] is False
    # D6 defers industry-specific decomposition. NAV is accepted as input
    # metadata but does not change the V1 EPS x target P/E valuation.
    assert holding.metadata["nav_per_share_received"] == 500.0
    assert holding.expected_fair_value == nonfin.expected_fair_value
    assert holding.scenarios["base"].fair_value == nonfin.scenarios["base"].fair_value


def test_numeric_benchmark_series_never_claims_pit_provenance():
    result = ValuationEngine().calculate_valuation(
        1, 101, "BANK", 1000.0, make_forecast(),
        industry_forward_pe_values=[8.0],
        industry_ttm_pe_values=[9.0],
    )
    provenance = result.metadata["benchmark_input_provenance"]
    assert provenance["status"] == "UNVERIFIABLE_NUMERIC_SERIES"
    assert provenance["point_in_time_claim"] is False
    assert provenance["identity_and_temporal_linkage"] == "NOT_VERIFIABLE_FROM_NUMERIC_VALUES"
    assert provenance["series"]["industry_forward_pe"]["valid_value_count"] == 1
    assert provenance["series"]["industry_ttm_pe"]["valid_value_count"] == 1

    empty = ValuationEngine().calculate_valuation(
        1, 101, "BANK", 1000.0, make_forecast(),
    )
    assert empty.metadata["benchmark_input_provenance"]["status"] == "NO_VALID_NUMERIC_VALUES"
    assert empty.metadata["benchmark_input_provenance"]["point_in_time_claim"] is False
    assert empty.target_pe_source == "INSUFFICIENT_DATA"
    assert empty.scenarios["base"].target_pe is None


def test_v1_uses_stage5_eps_without_recalculating_from_net_profit(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    forecast = make_forecast(150.0, 180.0, 210.0)
    # Deliberately make net profit inconsistent with the supplied Stage 5 EPS.
    forecast.scenario_forecasts.bear.net_profit = 9_000.0
    forecast.scenario_forecasts.base.net_profit = 12_000.0
    forecast.scenario_forecasts.bull.net_profit = 15_000.0
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, forecast
    )
    assert [result.scenarios[name].eps_forecast for name in ("bear", "base", "bull")] == [150.0, 180.0, 210.0]
    assert [result.scenarios[name].fair_value for name in ("bear", "base", "bull")] == [1050.0, 1260.0, 1470.0]


def test_v1_defers_undefined_flip_dependence_and_assumption_alerts(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    from src.valuation.parameters import SENSITIVITY_PERTURBATION, VALUATION_THRESHOLDS

    assert SENSITIVITY_PERTURBATION == 0.10
    assert VALUATION_THRESHOLDS["attractive_expected_upside"] == 15.0
    assert VALUATION_THRESHOLDS["attractive_base_upside"] == 5.0
    engine = ValuationEngine()
    flip_base = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0,
        make_forecast(150.0, 150.0, 250.0)
    )
    assert flip_base.valuation_status == "ATTRACTIVE"
    shocked = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0,
        make_forecast(135.0, 135.0, 225.0)
    )
    assert shocked.valuation_status == "FAIR"
    stable = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(180.0, 180.0, 180.0),
        scenario_pe_adjustments={"bear": -0.10, "base": 0.0, "bull": 0.20},
        scenario_pe_rationales={
            "bear": "Higher risk compresses justified multiple.",
            "base": "Historical median is neutral.",
            "bull": "Better quality supports premium.",
        },
    )
    eps_risk = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(80.0, 180.0, 320.0),
        forecast_reliability_score=20.0,
        probability_confidence=50.0, data_quality_score=20.0,
    )
    deferred = (
        "ASSESSMENT_FLIP_RISK", "HIGH_MULTIPLE_DEPENDENCE",
        "HIGH_EPS_DEPENDENCE", "MARGIN_ASSUMPTION_RISK",
        "HIGH_IMPACT_HIGH_UNCERTAINTY",
    )
    for result in (flip_base, shocked, stable, eps_risk):
        for name in deferred:
            assert not any(name in item for item in result.alerts)
            assert not any(name in item for item in result.valuation_risk_flags)
    # Historical P2 failing-first cases are retained as meaningful V1 status
    # and sensitivity checks; D1-D5 defer undefined alert formulas/thresholds.
    assert flip_base.valuation_status == "ATTRACTIVE"
    assert shocked.valuation_status == "FAIR"
    assert flip_base.scenarios["base"].fair_value != shocked.scenarios["base"].fair_value
    assert stable.scenarios["bear"].fair_value < stable.scenarios["base"].fair_value
    assert stable.scenarios["base"].fair_value < stable.scenarios["bull"].fair_value
    assert eps_risk.driver_impact


# P3 additions: traceable one-at-a-time sensitivity + non-finite input guards.
# Existing tests above untouched.
def test_p3_sensitivity_recomputes_from_valuation_identity(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    from src.valuation.parameters import SENSITIVITY_PERTURBATION

    engine = ValuationEngine()
    result = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast()
    )
    base = result.scenarios["base"]
    assert base.fair_value is not None
    expected_effect = abs(base.fair_value * SENSITIVITY_PERTURBATION)
    assert expected_effect > 0
    # FV = EPS x target P/E is linear in each driver, so each one-at-a-time
    # shock moves fair value by exactly |FV x p|; the 50/50 split is a
    # documented property of the identity, not an invented weighting.
    assert abs(result.driver_impact["EPS"] - 50.0) < 1e-6
    assert abs(result.driver_impact["TARGET_PE"] - 50.0) < 1e-6
    assert abs(sum(result.driver_impact.values()) - 100.0) < 1e-6
    again = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast()
    )
    assert again.driver_impact == result.driver_impact
    assert again.review_priority == result.review_priority


def test_p3_nan_eps_is_guarded_as_invalid():
    import math

    nan = float("nan")
    engine = ValuationEngine()
    result = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0,
        make_forecast(nan, nan, nan),
    )
    assert result.scenarios["bear"].fair_value is None
    assert result.expected_fair_value is None
    assert result.metadata["scenario_dispersion"] is None
    for scenario in result.scenarios.values():
        assert scenario.fair_value is None or math.isfinite(scenario.fair_value)
    assert result.valuation_driver_ranking == []
    assert result.driver_impact == {}


def test_p3_zero_and_negative_price_guarded(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    engine = ValuationEngine()
    for price in (0.0, -100.0):
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", price, make_forecast()
        )
        assert result.current_price is None
        assert result.scenarios["base"].forward_pe is None
        assert result.margin_of_safety_pct is None
        # Upside cannot be computed without a valid price, so the
        # pre-existing INSUFFICIENT_DATA guard applies; fair value itself
        # (EPS x target P/E) stays valid and finite.
        assert result.valuation_status == "INSUFFICIENT_DATA"
        assert result.scenarios["base"].fair_value == 1260.0


def test_p3_nonfinite_benchmark_series_filtered():
    polluted = [7.0, float("nan"), float("inf"), -float("inf"), None, 7.0, 8.0]
    with pytest.raises(UnsupportedHistoricalPEInputError):
        ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=polluted,
        )

def test_p3_nonfinite_scores_fall_back_to_defaults():
    engine = ValuationEngine()
    nan = float("nan")
    guarded = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        forecast_reliability_score=nan,
        probability_confidence=nan, data_quality_score=nan,
    )
    defaulted = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        forecast_reliability_score=None,
        probability_confidence=50.0, data_quality_score=100.0,
    )
    assert guarded.valuation_confidence == defaulted.valuation_confidence
    assert guarded.driver_uncertainty == defaulted.driver_uncertainty


def test_p3_flip_dependence_alerts_remain_explicitly_unresolved(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    engine = ValuationEngine()
    flip_base = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0,
        make_forecast(150.0, 150.0, 250.0)
    )
    assert flip_base.valuation_status == "ATTRACTIVE"
    vocab = " ".join(flip_base.alerts + flip_base.valuation_risk_flags)
    for name in ("ASSESSMENT_FLIP_RISK", "HIGH_MULTIPLE_DEPENDENCE",
                 "HIGH_EPS_DEPENDENCE", "MARGIN_ASSUMPTION_RISK",
                 "HIGH_IMPACT_HIGH_UNCERTAINTY"):
        # P3 independently pins the attractive classification case: no
        # invented formula may emit these deferred alerts under V1.
        assert name not in vocab


# P4 additions: actual industry peer count in the output contract.
# Existing tests above untouched.
def test_p4_peer_count_below_minimum_falls_back():
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        industry_forward_pe_values=[6.0] * 7,
    )
    assert result.industry_peer_count == 0
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.industry_forward_pe_median is None
    assert result.metadata["benchmark_input_provenance"]["series"]["industry_forward_pe"]["valid_value_count"] == 7
    assert "INSUFFICIENT_PEER_DATA" not in result.valuation_risk_flags

def test_p4_peer_count_at_minimum_is_informational_only():
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        industry_forward_pe_values=[6.0] * 8,
    )
    assert result.industry_peer_count == 0
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.scenarios["base"].target_pe is None
    assert result.industry_forward_pe_median is None
    assert result.metadata["benchmark_input_provenance"]["series"]["industry_forward_pe"]["valid_value_count"] == 8


def test_p4_peer_count_above_minimum_and_median_provenance():
    values = [5.0, 6.0, 6.0, 7.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0]
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        industry_forward_pe_values=values,
    )
    assert result.industry_peer_count == 0
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.industry_forward_pe_median is None
    assert result.scenarios["base"].target_pe is None
    assert result.metadata["benchmark_input_provenance"]["series"]["industry_forward_pe"]["valid_value_count"] == len(values)

def test_p4_peer_count_filters_invalid_values():
    polluted = [6.0] * 8 + [float("nan"), float("inf"), -float("inf"), None, 0.0, -3.0]
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        industry_forward_pe_values=polluted,
    )
    assert result.industry_peer_count == 0
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.industry_forward_pe_median is None
    assert result.scenarios["base"].target_pe is None
    assert result.metadata["benchmark_input_provenance"]["series"]["industry_forward_pe"]["valid_value_count"] == 10

def test_p4_peer_count_empty_data_reports_zero_and_falls_back():
    engine = ValuationEngine()
    for peers in (None, [], [None, float("nan"), 0.0, -1.0]):
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            industry_forward_pe_values=peers,
        )
        assert result.industry_peer_count == 0
        assert result.industry_forward_pe_median is None
        assert result.target_pe_source == "INSUFFICIENT_DATA"
        assert result.scenarios["base"].target_pe is None


def test_p4_industry_ttm_is_informational_only():
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        industry_forward_pe_values=[6.0] * 7,
        industry_ttm_pe_values=[5.0, 6.0, 7.0],
    )
    assert result.industry_peer_count == 0
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.scenarios["base"].target_pe is None
    assert result.industry_ttm_pe_median is None
    assert result.metadata["benchmark_input_provenance"]["series"]["industry_ttm_pe"]["valid_value_count"] == 3


# P5 additions: PIT and adversarial input audit. Existing tests above untouched.
def _assert_all_p5_outputs_finite_or_none(result):
    import math

    values = [
        result.current_price,
        result.expected_fair_value,
        result.margin_of_safety_pct,
        result.valuation_confidence,
        result.valuation_data_quality,
        result.forecast_reliability_score,
        result.probability_confidence,
        result.historical_median_pe,
        result.industry_forward_pe_median,
        result.industry_ttm_pe_median,
    ]
    for scenario in result.scenarios.values():
        values.extend((
            scenario.target_pe,
            scenario.eps_forecast,
            scenario.forward_pe,
            scenario.fair_value,
            scenario.upside_downside_pct,
            scenario.probability,
        ))
    values.extend(result.driver_impact.values())
    values.extend(result.driver_uncertainty.values())
    values.extend(result.review_priority.values())
    for value in values:
        assert value is None or math.isfinite(value), f"non-finite output leaked: {value!r}"


def test_p5_nonfinite_price_yields_null_outputs(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    engine = ValuationEngine()
    for price in (float("nan"), float("inf"), -float("inf"), None, 0.0, -100.0):
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", price, make_forecast()
        )
        for scenario in result.scenarios.values():
            assert scenario.forward_pe is None
            assert scenario.upside_downside_pct is None
        assert result.margin_of_safety_pct is None
        assert result.valuation_status == "INSUFFICIENT_DATA"
        assert result.current_price is None
        # Fair value (EPS x target P/E) needs no price and stays valid.
        assert result.scenarios["base"].fair_value == 1260.0
        _assert_all_p5_outputs_finite_or_none(result)


def test_p5_missing_eps_is_not_applicable_not_zero():
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0,
        make_forecast(None, None, None),
    )
    for scenario in result.scenarios.values():
        assert scenario.forward_pe is None
        assert scenario.fair_value is None
        assert "NOT_APPLICABLE" in scenario.flags
    assert result.expected_fair_value is None
    assert result.valuation_status in {"NOT_APPLICABLE", "INSUFFICIENT_DATA"}
    assert result.valuation_driver_ranking == []
    _assert_all_p5_outputs_finite_or_none(result)


def test_p5_nonfinite_reliability_echo_sanitized():
    engine = ValuationEngine()
    for bad in (float("nan"), float("inf"), -float("inf")):
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=bad,
        )
        assert result.forecast_reliability_score is None
        assert "LOW_FORECAST_RELIABILITY" not in result.valuation_risk_flags
        assert not any("LOW_FORECAST_RELIABILITY" in alert for alert in result.alerts)
        _assert_all_p5_outputs_finite_or_none(result)
    defaulted = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        forecast_reliability_score=None,
    )
    guarded = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        forecast_reliability_score=float("nan"),
    )
    assert guarded.valuation_confidence == defaulted.valuation_confidence
    assert guarded.driver_uncertainty == defaulted.driver_uncertainty


def test_p5_nonfinite_probability_confidence_echo_finite():
    engine = ValuationEngine()
    for bad in (float("nan"), float("inf"), -float("inf"), None):
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            probability_confidence=bad,
        )
        assert result.probability_confidence == 50.0
        _assert_all_p5_outputs_finite_or_none(result)
    defaulted = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        probability_confidence=50.0,
    )
    guarded = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        probability_confidence=float("nan"),
    )
    assert guarded.driver_uncertainty == defaulted.driver_uncertainty
    assert guarded.valuation_confidence == defaulted.valuation_confidence


def test_p5_missing_data_quality_does_not_crash():
    engine = ValuationEngine()
    for quality, expected in ((None, 100.0), (float("nan"), 100.0), (150.0, 100.0), (-20.0, 0.0)):
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            data_quality_score=quality,
        )
        assert result.valuation_data_quality == expected
        _assert_all_p5_outputs_finite_or_none(result)
    missing = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        data_quality_score=None,
    )
    full = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        data_quality_score=100.0,
    )
    assert missing.valuation_confidence == full.valuation_confidence


def test_p5_numeric_values_outside_float_range_are_guarded():
    engine = ValuationEngine()
    outside_float_range = 10 ** 10000

    bad_price = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", outside_float_range, make_forecast(),
    )
    assert bad_price.scenarios["base"].forward_pe is None
    assert bad_price.scenarios["base"].upside_downside_pct is None
    assert bad_price.margin_of_safety_pct is None
    assert bad_price.valuation_status == "INSUFFICIENT_DATA"
    assert bad_price.current_price is None
    _assert_all_p5_outputs_finite_or_none(bad_price)

    bad_eps = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0,
        make_forecast(outside_float_range, 180.0, 210.0),
    )
    assert bad_eps.scenarios["bear"].eps_forecast is None
    assert bad_eps.scenarios["bear"].fair_value is None
    _assert_all_p5_outputs_finite_or_none(bad_eps)

    bad_quality = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        data_quality_score=outside_float_range,
    )
    assert bad_quality.valuation_data_quality == 100.0
    _assert_all_p5_outputs_finite_or_none(bad_quality)


def test_p5_nonfinite_multiple_adjustment_rejected():
    import pytest as _pytest

    engine = ValuationEngine()
    for bad in (float("nan"), float("inf"), -float("inf")):
        with _pytest.raises(ValueError, match="finite|bound"):
            engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
                scenario_pe_adjustments={"bull": bad},
                scenario_pe_rationales={"bull": "Probe of non-finite input handling."},
            )


def test_p5_nan_probability_evidence_rejected():
    import pytest as _pytest

    with _pytest.raises(ValueError, match="must be in"):
        ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            probability_evidence={"FUNDAMENTAL_DIRECTION": {"bear": float("nan"), "base": 0.5, "bull": 0.5}},
        )


def test_p5_datetime_echoes_normalized_to_utc():
    from datetime import datetime, timedelta, timezone

    engine = ValuationEngine()
    naive = datetime(2026, 3, 15, 12, 0, 0)
    aware = datetime(2026, 3, 15, 12, 0, 0, tzinfo=timezone(timedelta(hours=3, minutes=30)))
    kwargs = dict(
        company_id=1, period_id=101, industry_code="PETROCHEMICAL",
        current_price=1000.0, forecast_result=make_forecast(),
        valuation_date=naive,
        market_price_date=aware, data_cutoff_datetime=naive,
    )
    result = engine.calculate_valuation(**kwargs)
    assert result.valuation_date == datetime(2026, 3, 15, 12, 0, 0, tzinfo=timezone.utc)
    assert result.market_price_date == aware.astimezone(timezone.utc)
    assert result.data_cutoff_datetime == datetime(2026, 3, 15, 12, 0, 0, tzinfo=timezone.utc)
    # Mixed naive/aware inputs are mutually comparable after normalization.
    assert (result.valuation_date <= result.market_price_date) or (result.valuation_date > result.market_price_date)
    again = engine.calculate_valuation(**kwargs)
    assert again.valuation_date == result.valuation_date
    assert again.market_price_date == result.market_price_date
    assert again.data_cutoff_datetime == result.data_cutoff_datetime


def test_p5_default_cutoff_inherits_forecast_cutoff_normalized():
    from datetime import datetime, timezone

    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
    )
    assert result.data_cutoff_datetime == datetime(2026, 1, 1, tzinfo=timezone.utc)


def test_p5_undated_benchmark_series_carry_no_provenance():
    from datetime import datetime

    # Numeric benchmark arrays carry no identity/version/availability evidence.
    # They remain audit-only; no median, peer statistic or target is promoted.
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        industry_forward_pe_values=[6.0] * 8,
        valuation_date=datetime(2026, 6, 1),
        market_price_date=datetime(2026, 6, 1),
        data_cutoff_datetime=datetime(2026, 1, 1),
    )
    assert result.historical_median_pe is None
    assert result.industry_forward_pe_median is None
    assert result.industry_peer_count == 0
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.valuation_status == "INSUFFICIENT_DATA"
    provenance = result.metadata["benchmark_input_provenance"]
    assert provenance["valuation_eligible"] is False
    assert provenance["point_in_time_claim"] is False
    assert provenance["series"]["industry_forward_pe"]["valid_value_count"] == 8

def _p6_production_forecast():
    """Real pipeline-produced forecast via the Stage 5 production engine.

    Uses ForecastEngine.generate_forecast (the Stage 5 production
    constructor) with caller-declared context plus historical dispersion
    series, so all three scenarios carry valid EPS. No synthetic
    make_forecast fixture, no fabricated records, no bypassed constructors.
    """
    from datetime import datetime, timezone

    from src.forecast.engine import ForecastEngine

    context = {
        "seasonality_valid": True,
        "seasonal_baseline_revenue": 10000.0,
        "recent_run_rate_revenue": 9000.0,
        "baseline_revenue_growth": 0.10,
        "historical_operating_margin": 0.20,
        "historical_net_margin": 0.10,
        "share_count": 1000.0,
        "net_profit_is_attributable": True,
        "historical_revenue_series": [8000.0, 8500.0, 9000.0, 9500.0, 10000.0, 10500.0],
        "historical_operating_series": [(2000.0, 8000.0)] * 6,
        "historical_net_series": [(800.0, 8000.0)] * 6,
    }
    return ForecastEngine().generate_forecast(
        1, 101, "PETROCHEMICAL", context,
        data_cutoff_datetime=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def test_p6_production_path_real_stage5_forecast(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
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
        forecast_reliability_score=80.0,
    )
    assert result.target_pe_source == "TEST_ONLY_TARGET_PE"
    assert result.scenarios["base"].fair_value == 7.7
    assert result.valuation_status == "VERY_EXPENSIVE"
    assert result.data_cutoff_datetime == forecast.data_cutoff_datetime
    assert abs(sum(s.probability for s in result.scenarios.values()) - 1.0) < 1e-9
    for scenario in result.scenarios.values():
        assert scenario.fair_value is not None and math.isfinite(scenario.fair_value)
    assert set(result.valuation_driver_ranking) == {"EPS", "TARGET_PE"}


def test_p6_cutoff_pit_limitation_pinned(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    # V1 limitation re-asserted (P5 blocker stands): a valuation_date later
    # than data_cutoff_datetime is accepted without rejection or flag.
    # This pins the strongest valid boundary; genuine cross-validation
    # needs the contract decision recorded in the P5 report.
    from datetime import datetime

    engine = ValuationEngine()
    late = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        valuation_date=datetime(2026, 6, 1),
        market_price_date=datetime(2026, 6, 1),
        data_cutoff_datetime=datetime(2026, 1, 1),
    )
    assert late.valuation_status == "ATTRACTIVE"
    assert not any("PIT" in flag for flag in late.valuation_risk_flags)


def test_p6_missing_benchmarks_yield_guarded_nulls():
    import math

    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
    )
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.industry_peer_count == 0
    assert result.valuation_status == "INSUFFICIENT_DATA"
    assert result.expected_fair_value is None
    assert result.margin_of_safety_pct is None
    for scenario in result.scenarios.values():
        assert scenario.target_pe is None
        assert scenario.fair_value is None
    assert "INDUSTRY_BENCHMARK_INSUFFICIENT" not in result.valuation_risk_flags
    assert any("INSUFFICIENT_BENCHMARK_DATA" in alert for alert in result.alerts)
    for value in (result.expected_fair_value, result.margin_of_safety_pct):
        assert value is None or math.isfinite(value)


def test_p6_scenario_ordering_flag_and_probability_normalization(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    import math

    engine = ValuationEngine()
    inverted = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0,
        make_forecast(300.0, 180.0, 100.0)
    )
    assert "SCENARIO_ORDER_WARNING" in inverted.valuation_risk_flags
    assert inverted.scenarios["bear"].fair_value == 2100.0
    assert inverted.scenarios["base"].fair_value == 1260.0
    assert inverted.scenarios["bull"].fair_value == 700.0
    assert abs(sum(s.probability for s in inverted.scenarios.values()) - 1.0) < 1e-9
    evidence = {
        "FUNDAMENTAL_DIRECTION": {"bear": 0.1, "base": 0.3, "bull": 0.6},
        "FORECAST_DIRECTION": {"bear": 0.2, "base": 0.5, "bull": 0.3},
        "PROFITABILITY_ASSUMPTION_RISK": {"bear": 0.4, "base": 0.4, "bull": 0.2},
        "DATA_STRUCTURAL_RISK": {"bear": 0.5, "base": 0.3, "bull": 0.2},
    }
    blended = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(), probability_evidence=evidence,
    )
    assert abs(sum(s.probability for s in blended.scenarios.values()) - 1.0) < 1e-9
    assert all(
        math.isfinite(s.probability) and s.probability >= 0
        for s in blended.scenarios.values()
    )


def test_p6_invalid_eps_variants_never_fabricate_values():
    import math

    engine = ValuationEngine()
    for bear, base, bull in (
        (0.0, -5.0, 0.0),
        (float("nan"), float("nan"), float("nan")),
        (None, None, None),
    ):
        result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0,
            make_forecast(bear, base, bull),
        )
        for scenario in result.scenarios.values():
            assert scenario.forward_pe is None
            assert scenario.fair_value is None or math.isfinite(scenario.fair_value)
        assert result.expected_fair_value is None
        assert result.valuation_status in {"NOT_APPLICABLE", "INSUFFICIENT_DATA"}
        assert result.valuation_driver_ranking == []
        assert result.driver_impact == {}
    zero = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0,
        make_forecast(0.0, -5.0, 0.0),
    )
    assert "ZERO_EPS" in zero.scenarios["bear"].flags
    assert "NEGATIVE_EPS" in zero.scenarios["base"].flags
    assert zero.valuation_status == "NOT_APPLICABLE"


def test_p6_repeat_runs_identical_on_full_contract():
    import dataclasses

    engine = ValuationEngine()
    kwargs = dict(
        company_id=1, period_id=101, industry_code="PETROCHEMICAL",
        current_price=1000.0, forecast_result=make_forecast(),
        forecast_reliability_score=70.0,
        industry_forward_pe_values=[6.0] * 8, probability_confidence=60.0,
        data_quality_score=80.0,
        scenario_pe_adjustments={"bear": -0.10, "base": 0.0, "bull": 0.10},
        scenario_pe_rationales={
            "bear": "Higher earnings and discount-rate risk reduces justified multiple.",
            "base": "Historical median is the neutral benchmark.",
            "bull": "Improved sustainable earnings quality supports a modest multiple premium.",
        },
    )
    first = dataclasses.asdict(engine.calculate_valuation(**kwargs))
    second = dataclasses.asdict(engine.calculate_valuation(**kwargs))
    # Wall-clock calculation_timestamp is excluded; everything else must match.
    first.pop("calculation_timestamp")
    second.pop("calculation_timestamp")
    assert first == second


def test_p8_result_collections_and_caller_inputs_do_not_alias():
    probability_evidence = {
        "FUNDAMENTAL_DIRECTION": {"bear": 0.2, "base": 0.6, "bull": 0.2},
    }
    scenario_adjustments = {"bear": -0.10, "base": 0.0, "bull": 0.10}
    scenario_rationales = {
        "bear": "Higher risk reduces justified multiple.",
        "base": "Neutral benchmark remains unchanged.",
        "bull": "Improved quality supports a modest premium.",
    }
    result = ValuationEngine().calculate_valuation(
        1,
        101,
        "PETROCHEMICAL",
        1000.0,
        make_forecast(),
        probability_evidence=probability_evidence,
        scenario_pe_adjustments=scenario_adjustments,
        scenario_pe_rationales=scenario_rationales,
    )
    second = ValuationEngine().calculate_valuation(
        1,
        101,
        "PETROCHEMICAL",
        1000.0,
        make_forecast(),
        probability_evidence=probability_evidence,
        scenario_pe_adjustments=scenario_adjustments,
        scenario_pe_rationales=scenario_rationales,
    )

    result.scenarios["base"].flags.append("MUTATED")
    result.alerts.append("MUTATED")
    result.valuation_risk_flags.append("MUTATED")
    result.valuation_driver_ranking.append("MUTATED")
    result.driver_impact["MUTATED"] = 1.0
    result.metadata["probability_evidence"]["MUTATED"] = True

    assert "MUTATED" not in second.scenarios["base"].flags
    assert "MUTATED" not in second.alerts
    assert "MUTATED" not in second.valuation_risk_flags
    assert "MUTATED" not in second.valuation_driver_ranking
    assert "MUTATED" not in second.driver_impact
    assert "MUTATED" not in second.metadata["probability_evidence"]

    probability_evidence["FUNDAMENTAL_DIRECTION"]["bear"] = 0.99
    scenario_adjustments["bull"] = -0.20
    scenario_rationales["bull"] = "MUTATED"
    assert result.metadata["probability_evidence"]["family_distributions"]["FUNDAMENTAL_DIRECTION"]["bear"] != 0.99
    assert result.metadata["scenario_multiple_policy"]["adjustments"]["bull"] == 0.10
    assert result.metadata["scenario_multiple_policy"]["rationales"]["bull"] != "MUTATED"


def test_p6_regression_prior_behavior_preserved(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    engine = ValuationEngine()
    base_case = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        forecast_reliability_score=85.0,
        probability_confidence=90.0,
    )
    # Golden values pinned by the baseline report and P2-P5 runs.
    assert base_case.scenarios["bear"].fair_value == 1050.0
    assert base_case.scenarios["base"].fair_value == 1260.0
    assert base_case.scenarios["bull"].fair_value == 1470.0
    assert base_case.expected_fair_value == 1260.0
    assert base_case.margin_of_safety_pct == 26.0
    assert base_case.valuation_status == "ATTRACTIVE"
    assert base_case.target_pe_source == "TEST_ONLY_TARGET_PE"
    assert base_case.contract_version == "VALUATION_CONTRACT_V1"
    assert base_case.model_version == "STAGE7_V1"
    assert base_case.industry_peer_count == 0
    assert abs(base_case.driver_impact["EPS"] - 50.0) < 1e-6
    assert abs(base_case.driver_impact["TARGET_PE"] - 50.0) < 1e-6
    # Remove the test-only selector before checking the production boundary:
    # industry TTM observations remain informational and cannot supply Target P/E.
    monkeypatch.undo()
    ttm = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        industry_forward_pe_values=[6.0] * 7,
        industry_ttm_pe_values=[5.0, 6.0, 7.0],
    )
    assert ttm.target_pe_source == "INSUFFICIENT_DATA"
    assert ttm.scenarios["base"].target_pe is None
    # Unverifiable numeric P/E arrays are audit-only, not valid peer statistics.
    assert ttm.industry_ttm_pe_median is None
    assert ttm.industry_peer_count == 0
    benchmark_provenance = ttm.metadata["benchmark_input_provenance"]
    assert benchmark_provenance["valuation_eligible"] is False
    assert benchmark_provenance["point_in_time_claim"] is False
    assert benchmark_provenance["series"]["industry_ttm_pe"]["valid_value_count"] == 3
    assert benchmark_provenance["series"]["industry_forward_pe"]["valid_value_count"] == 7


def test_p10_expensive_base_upside_parameterized_outputs_unchanged(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    import dataclasses

    from src.valuation.parameters import VALUATION_THRESHOLDS

    # Spec section 35 requires the Expensive base-upside cutoff to be a stored
    # versioned parameter; the engine must consume that key (value 0.0 preserves
    # the pre-change '< 0.0' comparison exactly).
    assert VALUATION_THRESHOLDS["expensive_base_upside"] == 0.0
    engine = ValuationEngine()
    golden = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        forecast_reliability_score=85.0,
        probability_confidence=90.0,
    )
    assert golden.scenarios["bear"].fair_value == 1050.0
    assert golden.scenarios["base"].fair_value == 1260.0
    assert golden.scenarios["bull"].fair_value == 1470.0
    assert golden.expected_fair_value == 1260.0
    assert golden.margin_of_safety_pct == 26.0
    assert golden.valuation_status == "ATTRACTIVE"
    assert golden.contract_version == "VALUATION_CONTRACT_V1"
    assert golden.model_version == "STAGE7_V1"
    representation = dataclasses.asdict(golden)
    representation.pop("calculation_timestamp")
    # Exclude additive run-specific audit metadata when pinning the stable output.
    representation["metadata"].pop("parameter_selection")
    representation["metadata"].pop("parameter_consumption")
    representation["metadata"].pop("forecast_input_provenance")
    representation["metadata"].pop("benchmark_input_provenance")
    # This additive informational marker is not part of the stable valuation output.
    representation["metadata"].pop("industry_benchmark_fields_are_legacy_informational")
    repeated = dataclasses.asdict(engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        forecast_reliability_score=85.0, probability_confidence=90.0,
    ))
    repeated.pop("calculation_timestamp")
    for key in ("parameter_selection", "parameter_consumption", "forecast_input_provenance", "benchmark_input_provenance", "industry_benchmark_fields_are_legacy_informational"):
        repeated["metadata"].pop(key)
    assert representation == repeated
    # Boundary pair bracketing the parameterized cutoff: expected upside
    # <= -10 with base upside on each side of 0.0.
    expensive = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(70.0, 140.0, 150.0),
        forecast_reliability_score=85.0
    )
    assert expensive.valuation_status == "EXPENSIVE"
    fair = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(55.0, 145.0, 150.0),
        forecast_reliability_score=85.0
    )
    assert fair.valuation_status == "FAIR"


def test_p10_expensive_threshold_uses_immutable_genesis_snapshot_after_module_mutation(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    from src.valuation import parameters as valuation_parameters

    engine = ValuationEngine()
    original = valuation_parameters.VALUATION_THRESHOLDS["expensive_base_upside"]
    try:
        valuation_parameters.VALUATION_THRESHOLDS["expensive_base_upside"] = -50.0
        stable = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(70.0, 140.0, 150.0),
            forecast_reliability_score=85.0
        )
        # The import-time Genesis snapshot is immutable: mutating a live module
        # dictionary must not change the parameter set consumed by valuation.
        assert stable.scenarios["base"].upside_downside_pct == -2.0
        assert stable.valuation_status == "EXPENSIVE"
        assert (
            stable.metadata["parameter_selection"]["module_constants_modified_since_import"]
            is True
        )
    finally:
        valuation_parameters.VALUATION_THRESHOLDS["expensive_base_upside"] = original

    restored = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(70.0, 140.0, 150.0),
        forecast_reliability_score=85.0
    )
    assert restored.valuation_status == "EXPENSIVE"
    assert (
        restored.metadata["parameter_selection"]["module_constants_modified_since_import"]
        is False
    )


def test_p12_calculation_timestamp_utc_aware_and_deterministic(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    import dataclasses

    engine = ValuationEngine()
    result = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        forecast_reliability_score=85.0,
        probability_confidence=90.0,
    )
    # Timezone-aware UTC construction (no naive datetime.utcnow()).
    assert result.calculation_timestamp.tzinfo is not None
    assert result.calculation_timestamp.utcoffset() == timezone.utc.utcoffset(None)
    # Deterministic behavior unchanged apart from the wall-clock timestamp.
    second = engine.calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        forecast_reliability_score=85.0,
        probability_confidence=90.0,
    )
    first_dict = dataclasses.asdict(result)
    second_dict = dataclasses.asdict(second)
    first_dict.pop("calculation_timestamp")
    second_dict.pop("calculation_timestamp")
    assert first_dict == second_dict
    # Golden outputs pinned by prior runs are unaffected.
    assert result.scenarios["base"].fair_value == 1260.0
    assert result.expected_fair_value == 1260.0
    assert result.valuation_status == "ATTRACTIVE"


def _p32_ref(available_at, version=7):
    return ForecastInputRef(
        fact_key="EPS",
        report_version_id=version,
        available_at=available_at,
        source="CODAL",
    )


def _p32_kwargs(**overrides):
    params = dict(
        company_id=1,
        period_id=101,
        industry_code="PETROCHEMICAL",
        current_price=1000.0,
        forecast_result=make_forecast(),
    )
    params.update(overrides)
    return params


def _p53_stage5_forecast(
    input_refs=None,
    data_cutoff_datetime=datetime(2026, 1, 1, tzinfo=timezone.utc),
):
    """Produce a real Stage 5 result with declared provenance for P53.1."""
    context = {
        "seasonality_valid": True,
        "seasonal_baseline_revenue": 10000.0,
        "recent_run_rate_revenue": 9000.0,
        "baseline_revenue_growth": 0.10,
        "historical_operating_margin": 0.20,
        "historical_net_margin": 0.10,
        "share_count": 1000.0,
        "net_profit_is_attributable": True,
    }
    if input_refs is not None:
        context["input_refs"] = input_refs
    return ForecastEngine().generate_forecast(
        company_id=1,
        forecast_period_id=101,
        industry_code="PETROCHEMICAL",
        financial_context=context,
        data_cutoff_datetime=data_cutoff_datetime,
    )


def test_p32_input_refs_before_cutoff_leave_results_unchanged():
    import dataclasses

    engine = ValuationEngine()
    plain = engine.calculate_valuation(**_p32_kwargs())
    refs = [
        _p32_ref(datetime(2025, 12, 1)),
        _p32_ref(datetime(2025, 6, 15, tzinfo=timezone.utc), version=9),
    ]
    with_refs = engine.calculate_valuation(**_p32_kwargs(forecast_input_refs=refs))
    first = dataclasses.asdict(plain)
    second = dataclasses.asdict(with_refs)
    first.pop("calculation_timestamp")
    second.pop("calculation_timestamp")
    # Provenance is additive audit metadata; it must not alter numeric outputs.
    first["metadata"].pop("forecast_input_provenance")
    second["metadata"].pop("forecast_input_provenance")
    assert first == second


def test_p32_input_ref_after_cutoff_rejected_on_valuation_path():
    engine = ValuationEngine()
    with pytest.raises(ValueError, match="after the"):
        engine.calculate_valuation(
            **_p32_kwargs(forecast_input_refs=[_p32_ref(datetime(2026, 3, 1))])
        )


def test_p32_input_ref_at_cutoff_boundary_accepted(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    engine = ValuationEngine()
    result = engine.calculate_valuation(
        **_p32_kwargs(forecast_input_refs=[_p32_ref(datetime(2026, 1, 1))])
    )
    assert result.expected_fair_value == 1260.0
    assert result.valuation_status == "ATTRACTIVE"


def test_p32_timezone_equivalent_reference_is_accepted_at_cutoff():
    from datetime import timedelta

    result = ValuationEngine().calculate_valuation(
        **_p32_kwargs(
            data_cutoff_datetime=datetime(2026, 1, 1, tzinfo=timezone.utc),
            forecast_input_refs=[_p32_ref(
                datetime(2026, 1, 1, 3, tzinfo=timezone(timedelta(hours=3)))
            )],
        )
    )
    provenance = result.metadata["forecast_input_provenance"]
    assert provenance["status"] == "DECLARED_REFS_VERIFIED_COVERAGE_UNPROVEN"
    assert provenance["data_cutoff_datetime"] == "2026-01-01T00:00:00+00:00"
    assert provenance["accepted_ref_count"] == 1


def test_p32_valuation_date_is_not_used_as_a_data_cutoff():
    forecast = make_forecast()
    forecast.data_cutoff_datetime = None
    result = ValuationEngine().calculate_valuation(
        **_p32_kwargs(
            forecast_result=forecast,
            valuation_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
            forecast_input_refs=[_p32_ref(datetime(2025, 12, 1, tzinfo=timezone.utc))],
        )
    )
    provenance = result.metadata["forecast_input_provenance"]
    assert provenance["data_cutoff_datetime"] is None
    assert provenance["data_cutoff_source"] == "NOT_PROVIDED"
    assert provenance["status"] == "UNVERIFIABLE_NO_CALLER_CUTOFF"
    assert provenance["temporal_status"] == "NOT_VERIFIABLE"
    assert provenance["point_in_time_claim"] is False


def test_p32_input_ref_missing_date_rejected():
    engine = ValuationEngine()
    with pytest.raises(ValueError, match="without"):
        engine.calculate_valuation(**_p32_kwargs(forecast_input_refs=[_p32_ref(None)]))


def test_p32_input_refs_absent_preserves_legacy_path_but_marks_provenance_unverifiable(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    engine = ValuationEngine()
    result = engine.calculate_valuation(**_p32_kwargs(forecast_input_refs=None))
    assert result.valuation_status == "ATTRACTIVE"
    assert result.expected_fair_value == 1260.0
    provenance = result.metadata["forecast_input_provenance"]
    assert provenance["status"] == "UNVERIFIABLE_NO_DECLARED_REFS"
    assert provenance["temporal_status"] == "NOT_VERIFIABLE"
    assert provenance["point_in_time_claim"] is False
    assert provenance["coverage_status"] == "NOT_PROVEN"


def test_p32_declared_refs_are_temporally_checked_but_never_claim_full_pit_coverage():
    result = ValuationEngine().calculate_valuation(
        **_p32_kwargs(forecast_input_refs=[_p32_ref(datetime(2025, 12, 1))])
    )
    provenance = result.metadata["forecast_input_provenance"]
    assert provenance["status"] == "DECLARED_REFS_VERIFIED_COVERAGE_UNPROVEN"
    assert provenance["temporal_status"] == "DECLARED_REFS_WITHIN_CUTOFF"
    assert provenance["accepted_ref_count"] == 1
    assert provenance["accepted_fact_keys"] == ["EPS"]
    assert provenance["point_in_time_claim"] is False
    assert provenance["coverage_status"] == "NOT_PROVEN"


def test_p32_empty_fact_key_is_rejected_as_invalid_provenance():
    invalid = ForecastInputRef(
        fact_key=" ",
        report_version_id=7,
        available_at=datetime(2025, 12, 1),
        source="CODAL",
    )
    with pytest.raises(ValueError, match="non-empty fact_key"):
        ValuationEngine().calculate_valuation(
            **_p32_kwargs(forecast_input_refs=[invalid])
        )


@pytest.mark.parametrize("version", [0, -1, "7", True])
def test_p32_invalid_report_version_id_is_rejected(version):
    invalid = ForecastInputRef(
        fact_key="EPS",
        report_version_id=version,
        available_at=datetime(2025, 12, 1),
        source="CODAL",
    )
    with pytest.raises(ValueError, match="positive integer or None"):
        ValuationEngine().calculate_valuation(
            **_p32_kwargs(forecast_input_refs=[invalid])
        )


def test_p53_embedded_forecast_input_ref_at_cutoff_is_enforced_and_accepted():
    forecast = _p53_stage5_forecast([ForecastInputRef(
        fact_key="seasonal_baseline_revenue",
        report_version_id=7,
        available_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
        source="CODAL",
    )])
    assert forecast.assumptions["input_refs"][0]["fact_key"] == "seasonal_baseline_revenue"

    result = ValuationEngine().calculate_valuation(
        **_p32_kwargs(forecast_result=forecast)
    )
    repeated = ValuationEngine().calculate_valuation(
        **_p32_kwargs(forecast_result=forecast)
    )

    # This test supplies a genuine Stage 5 forecast, whose EPS and resulting
    # fair value are not the synthetic make_forecast() golden values. The
    # accepted-at-cutoff provenance is verified by the successful valuation
    # call above; assert the real forecast EPS is passed through unchanged.
    assert result.scenarios["base"].eps_forecast == forecast.scenario_forecasts.base.eps
    assert result.valuation_status == repeated.valuation_status
    assert result.expected_fair_value == repeated.expected_fair_value
    assert result.valuation_risk_flags == repeated.valuation_risk_flags


def test_p53_stage5_dropped_future_input_is_not_reintroduced_to_stage7():
    forecast = _p53_stage5_forecast([ForecastInputRef(
        fact_key="seasonal_baseline_revenue",
        report_version_id=7,
        available_at=datetime(2026, 1, 2, tzinfo=timezone.utc),
        source="CODAL",
    )])
    assert forecast.assumptions["pit_dropped_values"] == ["seasonal_baseline_revenue"]
    assert forecast.assumptions["input_refs"] == []
    assert forecast.assumptions["__input_refs"][0].available_at == datetime(
        2026, 1, 2, tzinfo=timezone.utc
    )

    # Stage 5 already removed the late value before producing EPS. Stage 7 must
    # value that guarded forecast, not reject its audit-only dropped ref.
    result = ValuationEngine().calculate_valuation(
        **_p32_kwargs(forecast_result=forecast)
    )
    assert result.scenarios["base"].eps_forecast == forecast.scenario_forecasts.base.eps
    provenance = result.metadata["forecast_input_provenance"]
    assert provenance["status"] == "PARTIAL_STAGE5_INPUTS_DROPPED_NO_ACCEPTED_REFS"
    assert provenance["stage5_dropped_input_facts"] == ["seasonal_baseline_revenue"]
    assert provenance["point_in_time_claim"] is False


def test_p53_embedded_forecast_input_ref_without_availability_is_rejected():
    forecast = _p53_stage5_forecast([ForecastInputRef(
        fact_key="seasonal_baseline_revenue",
        report_version_id=7,
        available_at=None,
        source="CODAL",
    )])
    assert forecast.assumptions["input_refs"][0]["available_at"] is None

    with pytest.raises(ValueError, match="without"):
        ValuationEngine().calculate_valuation(**_p32_kwargs(forecast_result=forecast))


def test_p53_explicit_empty_refs_do_not_bypass_embedded_forecast_provenance():
    forecast = _p53_stage5_forecast([ForecastInputRef(
        fact_key="seasonal_baseline_revenue",
        report_version_id=7,
        available_at=None,
        source="CODAL",
    )])

    with pytest.raises(ValueError, match="without"):
        ValuationEngine().calculate_valuation(
            **_p32_kwargs(forecast_result=forecast, forecast_input_refs=[])
        )


def test_p53_stage5_forecast_without_provenance_preserves_legacy_path():
    forecast = _p53_stage5_forecast()
    assert forecast.assumptions["input_refs"] == []
    assert forecast.assumptions["undeclared_mandatory_inputs"]

    result = ValuationEngine().calculate_valuation(
        **_p32_kwargs(forecast_result=forecast)
    )

    assert result.scenarios["base"].eps_forecast == forecast.scenario_forecasts.base.eps


def test_p53_stage5_runtime_cutoff_fallback_is_not_reported_as_verified():
    forecast = _p53_stage5_forecast(data_cutoff_datetime=None)
    assert forecast.assumptions["data_cutoff_source"] == "STAGE5_RUNTIME_FALLBACK_UNVERIFIED"
    assert forecast.assumptions["temporal_provenance_status"] == "UNVERIFIABLE_NO_CALLER_CUTOFF"
    assert forecast.assumptions["pit_valid"] is None

    result = ValuationEngine().calculate_valuation(**_p32_kwargs(forecast_result=forecast))
    provenance = result.metadata["forecast_input_provenance"]
    assert provenance["data_cutoff_source"] == "STAGE5_RUNTIME_FALLBACK_UNVERIFIED"
    assert provenance["status"] == "UNVERIFIABLE_NO_DECLARED_REFS"
    assert provenance["temporal_status"] == "NOT_VERIFIABLE"
    assert provenance["point_in_time_claim"] is False
    assert result.scenarios["base"].eps_forecast == forecast.scenario_forecasts.base.eps


def _p33_snapshot():
    from src.valuation.parameters import GENESIS_VERSION

    return {record.parameter_name: record.parameter_value for record in GENESIS_VERSION.records}


def test_p33_genesis_snapshot_matches_live_constants():
    import src.valuation.parameters as params

    snapshot = _p33_snapshot()
    assert snapshot["VALUATION_THRESHOLDS.attractive_expected_upside"] == params.VALUATION_THRESHOLDS["attractive_expected_upside"] == 15.0
    assert snapshot["SENSITIVITY_PERTURBATION"] == params.SENSITIVITY_PERTURBATION == 0.10
    assert snapshot["MIN_INDUSTRY_PEERS"] == params.MIN_INDUSTRY_PEERS == 8
    assert snapshot["MODEL_VERSION"] == params.MODEL_VERSION == "STAGE7_V1"
    assert len(snapshot) == len(params.GENESIS_VERSION.records) == 59
    assert all(record.effective_from is None for record in params.GENESIS_VERSION.records)


def test_p33_result_carries_parameter_audit():
    import dataclasses

    engine = ValuationEngine()
    kwargs = dict(
        company_id=1,
        period_id=101,
        industry_code="PETROCHEMICAL",
        current_price=1000.0,
        forecast_result=make_forecast(),
    )
    first = engine.calculate_valuation(**kwargs)
    second = engine.calculate_valuation(**kwargs)
    assert first.metadata["parameter_set_version"] == "STAGE7_V1/GENESIS"
    assert first.metadata["parameter_snapshot"] == _p33_snapshot()
    first_dict = dataclasses.asdict(first)
    second_dict = dataclasses.asdict(second)
    first_dict.pop("calculation_timestamp")
    second_dict.pop("calculation_timestamp")
    assert first_dict == second_dict


def test_p33_resolve_exact_key_and_missing_raises():
    from src.valuation.parameters import DEFAULT_REGISTRY, resolve_parameter_set

    assert resolve_parameter_set("STAGE7_V1/GENESIS", DEFAULT_REGISTRY).model_version == "STAGE7_V1"
    with pytest.raises(KeyError):
        resolve_parameter_set("STAGE7_V99/NOPE", DEFAULT_REGISTRY)


def test_p33_as_of_without_dated_records_raises():
    from src.valuation.parameters import DEFAULT_REGISTRY, resolve_parameter_set_as_of

    with pytest.raises(LookupError, match="R8"):
        resolve_parameter_set_as_of(datetime(2026, 1, 1), DEFAULT_REGISTRY)
    with pytest.raises(LookupError):
        resolve_parameter_set_as_of(None, DEFAULT_REGISTRY)


def test_s7_implement_068_as_of_rejects_undocumented_effective_date():
    from src.valuation.parameters import (
        ParameterEffectiveDateEvidenceError,
        ParameterRegistry,
        ParameterSetVersion,
        resolve_parameter_set_as_of,
    )

    dated = ParameterSetVersion(
        model_version="STAGE7_V1",
        version_key="TEST/UNPROVEN_DATE",
        effective_from=datetime(2025, 1, 1),
        records=(),
    )
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        resolve_parameter_set_as_of(datetime(2025, 6, 1), ParameterRegistry((dated,)))


def test_s7_implement_068_registry_rejects_non_version_entries():
    from src.valuation.parameters import ParameterRegistry, ParameterRegistryInvalidError

    with pytest.raises(ParameterRegistryInvalidError, match="ParameterSetVersion"):
        ParameterRegistry(versions=(object(),))


def _p33_synthetic_registry():
    from src.valuation.parameters import ParameterRegistry, ParameterSetVersion

    v1 = ParameterSetVersion(model_version="STAGE7_V1", version_key="TEST/V1", effective_from=datetime(2025, 1, 1), records=())
    v2 = ParameterSetVersion(model_version="STAGE7_V1", version_key="TEST/V2", effective_from=datetime(2026, 1, 1), records=())
    return ParameterRegistry(versions=(v1, v2))


def test_p33_as_of_selection_mechanics():
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError, resolve_parameter_set_as_of

    registry = _p33_synthetic_registry()
    # Synthetic effective_from dates have no approved evidence; every as-of
    # request must fail closed regardless of the requested boundary.
    for as_of in (datetime(2026, 1, 1), datetime(2025, 6, 1), datetime(2025, 12, 31), datetime(2024, 1, 1)):
        with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
            resolve_parameter_set_as_of(as_of, registry)


def test_p33_as_of_overlap_raises_ambiguity():
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError, ParameterRegistry, ParameterSetVersion, resolve_parameter_set_as_of

    dup = ParameterRegistry(
        versions=(
            ParameterSetVersion(model_version="M", version_key="TEST/A", effective_from=datetime(2025, 1, 1), records=()),
            ParameterSetVersion(model_version="M", version_key="TEST/B", effective_from=datetime(2025, 1, 1), records=()),
        )
    )
    # The resolver cannot make an ambiguity claim from unsupported dates.
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        resolve_parameter_set_as_of(datetime(2025, 6, 1), dup)


# ---------------------------------------------------------------------------
# Final P35 — parameter consumption, explicit version-key selection, provenance.
# All tests go through the public ValuationEngine.calculate_valuation entry
# point. Synthetic versions are clearly labelled TEST/* and are never registered
# in DEFAULT_REGISTRY.
# ---------------------------------------------------------------------------
def _p35_version(
    key, effective_from, overrides=None, drop=(), duplicate=None,
    record_updates=None, effective_until=None, model_version="STAGE7_V1",
):
    from dataclasses import replace
    from src.valuation.parameters import ParameterRecord, ParameterSetVersion, live_genesis_parameter_set

    overrides = overrides or {}
    record_updates = record_updates or {}
    records = []
    for record in live_genesis_parameter_set().records:
        if record.parameter_name in drop:
            continue
        updates = dict(record_updates.get(record.parameter_name, {}))
        updates["parameter_value"] = updates.get(
            "parameter_value", overrides.get(record.parameter_name, record.parameter_value)
        )
        records.append(replace(record, **updates))
    if duplicate:
        records.append(ParameterRecord(duplicate, 1.0, None, "duplicate"))
    return ParameterSetVersion(
        model_version, key, effective_from, tuple(records), effective_until=effective_until
    )


def _p35_registry(*versions):
    from src.valuation.parameters import ParameterRegistry

    return ParameterRegistry(versions=tuple(versions))


def _p35_call(**kwargs):
    base = dict(
        company_id=1, period_id=101, industry_code="PETROCHEMICAL", current_price=1000.0,
        forecast_result=make_forecast(70.0, 140.0, 150.0),
        forecast_reliability_score=85.0,
    )
    base.update(kwargs)
    return ValuationEngine().calculate_valuation(**base)


def test_p35_legacy_path_provenance_is_truthful_and_unchanged():
    result = _p35_call()
    selection = result.metadata["parameter_selection"]
    assert selection["mode"] == "FIXED_GENESIS_LEGACY"
    assert selection["point_in_time_selection_applied"] is False
    assert selection["effective_from"] is None
    assert selection["data_cutoff_datetime"] == "2026-01-01T00:00:00+00:00"
    assert selection["data_cutoff_used_for_parameter_selection"] is False
    assert selection["module_constants_modified_since_import"] is False
    assert "NOT verified" in selection["caveat"]
    assert result.metadata["parameter_snapshot"] == _p33_snapshot()
    assert len(result.metadata["parameter_snapshot"]) == 59
    consumption = result.metadata["parameter_consumption"]
    assert consumption["source"] == "SELECTED_PARAMETER_SET_ONLY"
    assert consumption["recorded_not_consumed_names"] == [
        "ALERT_THRESHOLDS.high_dependence_share", "INDUSTRY_TARGET_PE",
        "SCENARIO_PE_MULTIPLIER.base", "SCENARIO_PE_MULTIPLIER.bear", "SCENARIO_PE_MULTIPLIER.bull",
    ]
    assert len(consumption["consumed_names"]) == 54
    assert consumption["hard_coded_literals_outside_registry"] == []


def test_p35_default_path_keeps_fixed_genesis_when_module_constants_change(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    from src.valuation import parameters as params

    original = params.VALUATION_THRESHOLDS["expensive_base_upside"]
    try:
        params.VALUATION_THRESHOLDS["expensive_base_upside"] = -50.0
        mutated = _p35_call()
        assert mutated.valuation_status == "EXPENSIVE"
        assert mutated.metadata["parameter_snapshot"]["VALUATION_THRESHOLDS.expensive_base_upside"] == 0.0
        assert mutated.metadata["parameter_selection"]["module_constants_modified_since_import"] is True
    finally:
        params.VALUATION_THRESHOLDS["expensive_base_upside"] = original
    restored = _p35_call()
    assert restored.valuation_status == "EXPENSIVE"
    assert restored.metadata["parameter_snapshot"]["VALUATION_THRESHOLDS.expensive_base_upside"] == 0.0
    assert restored.metadata["parameter_selection"]["module_constants_modified_since_import"] is False


def test_p35_default_genesis_is_stable_after_scalar_and_nested_constant_mutation():
    from src.valuation import parameters as params

    original_perturbation = params.SENSITIVITY_PERTURBATION
    original_weight = params.SCENARIO_WEIGHTS["bear"]
    try:
        params.SENSITIVITY_PERTURBATION = 0.25
        params.SCENARIO_WEIGHTS["bear"] = 0.90
        result = _p35_call()
    finally:
        params.SENSITIVITY_PERTURBATION = original_perturbation
        params.SCENARIO_WEIGHTS["bear"] = original_weight

    assert result.metadata["parameter_snapshot"] == _p33_snapshot()
    assert result.metadata["parameter_snapshot"]["SENSITIVITY_PERTURBATION"] == 0.10
    assert result.metadata["parameter_snapshot"]["SCENARIO_WEIGHTS.bear"] == 0.20
    assert result.metadata["parameter_selection"]["module_constants_modified_since_import"] is True


def test_p35_explicit_version_key_governs_calculation_without_pit_claim(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    v1 = _p35_version("TEST/V1", datetime(2025, 1, 1))
    v2 = _p35_version(
        "TEST/V2", datetime(2026, 1, 1),
        overrides={"VALUATION_THRESHOLDS.expensive_base_upside": -50.0, "MODEL_VERSION": "TEST_MODEL_V2"},
    )
    registry = _p35_registry(v1, v2)
    v1_result = _p35_call(parameter_registry=registry, parameter_version_key="TEST/V1")
    v2_result = _p35_call(parameter_registry=registry, parameter_version_key="TEST/V2")
    # The selected set changes the classification (parameter genuinely consumed).
    assert v1_result.valuation_status == "EXPENSIVE"
    assert v2_result.valuation_status == "FAIR"
    assert v1_result.metadata["parameter_set_version"] == "TEST/V1"
    assert v2_result.metadata["parameter_set_version"] == "TEST/V2"
    # The explicitly requested V1 is used; no historical eligibility is inferred.
    assert v1_result.metadata["parameter_snapshot"]["VALUATION_THRESHOLDS.expensive_base_upside"] == 0.0
    assert v1_result.model_version == "STAGE7_V1"
    # Snapshot agrees with the consumed value and identity of the selected set.
    assert v2_result.metadata["parameter_snapshot"]["VALUATION_THRESHOLDS.expensive_base_upside"] == -50.0
    assert v2_result.model_version == "TEST_MODEL_V2"
    selection = v2_result.metadata["parameter_selection"]
    assert selection["mode"] == "EXPLICIT_VERSION_KEY"
    assert selection["point_in_time_selection_applied"] is False
    assert selection["as_of_requested"] is None
    assert selection["as_of_source"] is None
    assert selection["effective_from"] == "2026-01-01T00:00:00+00:00"
    assert selection["data_cutoff_used_for_parameter_selection"] is False
    assert selection["historical_parameter_verification"] == "NOT_VERIFIED_EXPLICIT_VERSION"
    assert "NOT verified" in selection["caveat"]
    assert selection["module_constants_modified_since_import"] is None
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2026, 6, 1))
    with pytest.raises(ValueError, match="cannot be combined"):
        _p35_call(
            parameter_registry=registry,
            parameter_version_key="TEST/V2",
            parameter_as_of=datetime(2026, 6, 1),
        )
    with pytest.raises(KeyError, match="Unknown Stage 7 parameter version"):
        _p35_call(parameter_registry=registry, parameter_version_key="TEST/UNKNOWN")


def test_p35_selected_set_governs_alerts_and_scenario_weights(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    from datetime import datetime as dt

    kwargs = dict(
        forecast_result=make_forecast(),
        forecast_reliability_score=50.0,
    )
    default = _p35_call(**kwargs)
    assert default.target_pe_source == "TEST_ONLY_TARGET_PE"
    assert "LOW_FORECAST_RELIABILITY" not in default.valuation_risk_flags
    v2 = _p35_version(
        "TEST/V2", dt(2026, 1, 1),
        overrides={
            "ALERT_THRESHOLDS.low_forecast_reliability": 60.0,
            "SCENARIO_WEIGHTS.bear": 0.5, "SCENARIO_WEIGHTS.base": 0.3, "SCENARIO_WEIGHTS.bull": 0.2,
        },
    )
    selected = _p35_call(
        parameter_registry=_p35_registry(v2), parameter_version_key="TEST/V2", **kwargs
    )
    assert selected.target_pe_source == "TEST_ONLY_TARGET_PE"
    assert "LOW_FORECAST_RELIABILITY" in selected.valuation_risk_flags
    assert [round(selected.scenarios[n].probability, 9) for n in ("bear", "base", "bull")] == [0.5, 0.3, 0.2]
    assert selected.expected_fair_value == round(0.5 * 1050.0 + 0.3 * 1260.0 + 0.2 * 1470.0, 2)
    assert selected.metadata["industry_benchmark_fields_are_legacy_informational"] is True
    assert selected.industry_peer_count == 0
    assert selected.industry_forward_pe_median is None
    assert selected.metadata["parameter_selection"]["mode"] == "EXPLICIT_VERSION_KEY"
    assert selected.metadata["parameter_selection"]["point_in_time_selection_applied"] is False


def test_p35_missing_or_ambiguous_as_of_selection_fails_closed():
    from datetime import datetime as dt
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError

    v1 = _p35_version("TEST/V1", dt(2025, 1, 1))
    # cutoff before every dated version
    with pytest.raises(LookupError):
        _p35_call(parameter_registry=_p35_registry(v1), data_cutoff_datetime=dt(2024, 1, 1))
    # registry supplied with neither an effective cutoff nor an as-of instant:
    # none is inferred (valuation_date is never a substitute)
    with pytest.raises(LookupError, match="as-of instant"):
        _p35_call(
            parameter_registry=_p35_registry(v1),
            forecast_result=_d9_forecast_without_cutoff(),
            valuation_date=dt(2025, 6, 1),
        )
    # as-of requested against the default registry (undated genesis only)
    with pytest.raises(LookupError, match="R8"):
        _p35_call(parameter_as_of=dt(2026, 1, 1))
    # ambiguous effective dates
    dup = _p35_registry(_p35_version("TEST/A", dt(2025, 1, 1)), _p35_version("TEST/B", dt(2025, 1, 1)))
    # Unsupported dates cannot establish ambiguity or a historical winner.
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        _p35_call(parameter_registry=dup, data_cutoff_datetime=dt(2025, 6, 1))


def test_p35_invalid_parameter_set_raises_without_fallback_to_constants():
    from datetime import datetime as dt
    from src.valuation.parameters import ParameterSetInvalidError

    cases = (
        _p35_version("TEST/MISSING", dt(2026, 1, 1), drop=("MIN_INDUSTRY_PEERS",)),
        _p35_version("TEST/NAN", dt(2026, 1, 1), overrides={"RISK_THRESHOLDS.high_bear_downside": float("nan")}),
        _p35_version("TEST/BOOL", dt(2026, 1, 1), overrides={"SENSITIVITY_PERTURBATION": True}),
        _p35_version("TEST/DUP", dt(2026, 1, 1), duplicate="MIN_INDUSTRY_PEERS"),
    )
    for version in cases:
        with pytest.raises(ParameterSetInvalidError):
            _p35_call(parameter_registry=_p35_registry(version), parameter_version_key=version.version_key)
    with pytest.raises(ParameterSetInvalidError, match="MIN_INDUSTRY_PEERS"):
        _p35_call(parameter_registry=_p35_registry(cases[0]), parameter_version_key=cases[0].version_key)


def test_p35_isolation_from_global_mutation_and_snapshot_aliasing(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    import dataclasses

    from src.valuation import parameters as params
    from src.valuation.parameters import consume_parameter_set, live_genesis_parameter_set

    v2 = _p35_version("TEST/V2", datetime(2026, 1, 1))
    kwargs = dict(parameter_registry=_p35_registry(v2), parameter_version_key="TEST/V2")
    before = _p35_call(**kwargs)
    original = params.VALUATION_THRESHOLDS["expensive_base_upside"]
    try:
        params.VALUATION_THRESHOLDS["expensive_base_upside"] = -50.0
        after = _p35_call(**kwargs)
    finally:
        params.VALUATION_THRESHOLDS["expensive_base_upside"] = original
    # Explicit-key mode reads only the selected set: global mutation cannot leak in.
    assert after.valuation_status == before.valuation_status == "EXPENSIVE"
    # Mutating a returned snapshot cannot alter later results or module state.
    before.metadata["parameter_snapshot"]["INDUSTRY_TARGET_PE"]["LEAK"] = 1.0
    before.metadata["parameter_snapshot"]["SCENARIO_WEIGHTS.bear"] = 99.0
    assert params.INDUSTRY_TARGET_PE == {}
    again = _p35_call(**kwargs)
    assert again.metadata["parameter_snapshot"]["INDUSTRY_TARGET_PE"] == {}
    assert again.metadata["parameter_snapshot"]["SCENARIO_WEIGHTS.bear"] == 0.20
    # Genesis records do not alias the live mutable dict either.
    assert all(
        record.parameter_value is not params.INDUSTRY_TARGET_PE
        for record in params.GENESIS_VERSION.records
    )
    consumed = consume_parameter_set(live_genesis_parameter_set())
    with pytest.raises(TypeError):
        consumed.scenario_weights["bear"] = 1.0
    with pytest.raises(dataclasses.FrozenInstanceError):
        consumed.min_industry_peers = 1


def test_p35_repeated_explicit_version_calculations_are_deterministic():
    import dataclasses

    registry = _p35_registry(_p35_version("TEST/V1", datetime(2025, 1, 1)))
    runs = []
    for _ in range(3):
        result = _p35_call(parameter_registry=registry, parameter_version_key="TEST/V1")
        payload = dataclasses.asdict(result)
        payload.pop("calculation_timestamp")
        runs.append(payload)
    assert runs[0] == runs[1] == runs[2]


# ---------------------------------------------------------------------------
# D9 — historical parameter selection is governed by the effective data cutoff.
# Synthetic versions are labelled TEST/* and never registered in
# DEFAULT_REGISTRY. No real effective dates are invented: the undated Genesis
# set stays undated and is never eligible for dated selection.
# ---------------------------------------------------------------------------
def _d9_forecast_without_cutoff():
    """Minimal stand-in exposing only what the engine reads, with no cutoff."""
    from types import SimpleNamespace

    base = make_forecast(70.0, 140.0, 150.0)
    return SimpleNamespace(
        company_id=base.company_id,
        forecast_period_id=base.forecast_period_id,
        scenario_forecasts=base.scenario_forecasts,
        assumptions={},
        data_cutoff_datetime=None,
    )


def _d9_registry():
    v1 = _p35_version("TEST/V1", datetime(2025, 1, 1))
    v2 = _p35_version(
        "TEST/V2", datetime(2026, 1, 1),
        overrides={"VALUATION_THRESHOLDS.expensive_base_upside": -50.0, "MODEL_VERSION": "TEST_MODEL_V2"},
    )
    return _p35_registry(v1, v2)


def test_d9_effective_cutoff_governs_selection_not_valuation_date(monkeypatch):
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError

    registry = _d9_registry()
    cutoff = datetime(2025, 6, 1)
    governing, source = ValuationEngine._resolve_parameter_governing_timestamp(registry, None, cutoff)
    assert governing == datetime(2025, 6, 1)
    assert source == "EFFECTIVE_DATA_CUTOFF"
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        _p35_call(parameter_registry=registry, data_cutoff_datetime=cutoff, valuation_date=datetime(2026, 6, 1))

    # valuation_date does not become the cutoff or a substitute as-of instant.
    unresolved, unresolved_source = ValuationEngine._resolve_parameter_governing_timestamp(registry, None, None)
    assert unresolved is None
    assert unresolved_source is None
    with pytest.raises(LookupError, match="as-of instant"):
        _p35_call(parameter_registry=registry, forecast_result=_d9_forecast_without_cutoff(), valuation_date=cutoff)


def test_d9_unverified_effective_date_fails_closed_at_and_around_boundary():
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError

    registry = _d9_registry()
    for cutoff in (
        datetime(2026, 1, 1),
        datetime(2025, 12, 31, 23, 59, 59),
        datetime(2026, 1, 1, 0, 0, 1),
    ):
        with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
            _p35_call(parameter_registry=registry, data_cutoff_datetime=cutoff)


def test_d9_future_effective_version_is_rejected():
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError

    future_only = _p35_registry(_p35_version("TEST/FUTURE", datetime(2026, 1, 1)))
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        _p35_call(parameter_registry=future_only, data_cutoff_datetime=datetime(2025, 12, 31, 23, 59, 59))
    # The resolver also refuses a dated registry containing an older version;
    # ordering/effective_from cannot establish a valid historical winner.
    registry = _p35_registry(
        _p35_version("TEST/V1", datetime(2025, 1, 1)),
        _p35_version("TEST/FAR_FUTURE", datetime(2027, 1, 1)),
    )
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2026, 6, 1))


def test_d9_missing_eligible_dated_version_fails_closed_without_genesis_fallback():
    from src.valuation.parameters import DEFAULT_REGISTRY

    cutoff = datetime(2026, 1, 1)
    with pytest.raises(LookupError):
        _p35_call(parameter_registry=_p35_registry(), data_cutoff_datetime=cutoff)
    with pytest.raises(LookupError):
        _p35_call(parameter_registry=_p35_registry(_p35_version("TEST/UNDATED", None)), data_cutoff_datetime=cutoff)
    # The undated Genesis set never stands in for history.
    with pytest.raises(LookupError, match="R8"):
        _p35_call(parameter_registry=DEFAULT_REGISTRY, data_cutoff_datetime=cutoff)
    with pytest.raises(LookupError, match="R8"):
        _p35_call(parameter_as_of=cutoff)


def test_d9_overlapping_eligible_versions_are_deterministic():
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError

    dup = _p35_registry(
        _p35_version("TEST/A", datetime(2025, 1, 1)),
        _p35_version("TEST/B", datetime(2025, 1, 1)),
    )
    # Test dates cannot establish whether either version is valid or overlapping.
    older = _p35_version("TEST/OLD", datetime(2025, 1, 1))
    newer = _p35_version("TEST/NEW", datetime(2025, 6, 1))
    for versions in ((dup.versions[0], dup.versions[1]), (dup.versions[1], dup.versions[0]),
                     (older, newer), (newer, older)):
        with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
            _p35_call(parameter_registry=_p35_registry(*versions), data_cutoff_datetime=datetime(2025, 9, 1))


def test_d9_conflicting_parameter_as_of_is_rejected():
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError

    registry = _d9_registry()
    with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
        _p35_call(
            parameter_registry=registry,
            parameter_as_of=datetime(2025, 6, 1),
            data_cutoff_datetime=datetime(2026, 1, 1),
        )
    # Conflict with a cutoff inherited from the forecast is rejected as well.
    with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
        _p35_call(parameter_registry=registry, parameter_as_of=datetime(2025, 6, 1))
    # Also when no registry is supplied (default registry path).
    with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
        _p35_call(parameter_as_of=datetime(2025, 6, 1))
    # An identical instant (naive vs UTC-aware) is not a conflict.
    governing, source = ValuationEngine._resolve_parameter_governing_timestamp(
        registry, datetime(2026, 1, 1, tzinfo=timezone.utc), datetime(2026, 1, 1, tzinfo=timezone.utc)
    )
    assert governing == datetime(2026, 1, 1, tzinfo=timezone.utc)
    assert source == "EFFECTIVE_DATA_CUTOFF"
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        _p35_call(
            parameter_registry=registry,
            parameter_as_of=datetime(2026, 1, 1, tzinfo=timezone.utc),
            data_cutoff_datetime=datetime(2026, 1, 1),
        )


def test_d9_without_any_cutoff_caller_supplied_as_of_is_labelled_truthfully():
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError

    registry = _d9_registry()
    caller_as_of = datetime(2025, 6, 1)
    governing, source = ValuationEngine._resolve_parameter_governing_timestamp(registry, caller_as_of, None)
    assert governing == datetime(2025, 6, 1, tzinfo=timezone.utc)
    assert source == "CALLER_SUPPLIED"
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        _p35_call(
            parameter_registry=registry,
            forecast_result=_d9_forecast_without_cutoff(),
            parameter_as_of=caller_as_of,
            valuation_date=datetime(2026, 6, 1),
        )


def test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis():
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError

    legacy = _p35_call()
    legacy_sel = legacy.metadata["parameter_selection"]
    assert legacy_sel["mode"] == "FIXED_GENESIS_LEGACY"
    assert legacy_sel["point_in_time_selection_applied"] is False
    assert legacy_sel["historical_parameter_verification"] == "UNVERIFIED_LEGACY_GENESIS"
    assert legacy_sel["as_of_source"] is None
    assert legacy_sel["effective_from"] is None
    assert legacy_sel["data_cutoff_used_for_parameter_selection"] is False
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        _p35_call(parameter_registry=_d9_registry(), data_cutoff_datetime=datetime(2025, 6, 1))


def test_d9_legacy_path_stays_backward_compatible_and_never_claims_pit(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    # Even with an explicit, very old cutoff the legacy path keeps working on
    # the fixed Genesis snapshot and must not claim historical validity.
    result = _p35_call(data_cutoff_datetime=datetime(2020, 1, 1), valuation_date=datetime(2020, 1, 1))
    selection = result.metadata["parameter_selection"]
    assert result.valuation_status == "EXPENSIVE"
    assert selection["mode"] == "FIXED_GENESIS_LEGACY"
    assert selection["point_in_time_selection_applied"] is False
    assert selection["data_cutoff_used_for_parameter_selection"] is False
    assert selection["data_cutoff_datetime"] == "2020-01-01T00:00:00+00:00"
    assert "NOT verified" in selection["caveat"]
    assert result.metadata["parameter_set_version"] == "STAGE7_V1/GENESIS"
    assert result.metadata["parameter_snapshot"] == _p33_snapshot()
    assert len(result.metadata["parameter_snapshot"]) == 59
    consumption = result.metadata["parameter_consumption"]
    assert len(consumption["consumed_names"]) == 54
    assert len(consumption["recorded_not_consumed_names"]) == 5


def test_d9_cutoff_governed_selection_is_deterministic_on_repeat():
    import dataclasses
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError

    registry = _d9_registry()
    failures = []
    for _ in range(3):
        with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable") as excinfo:
            _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2025, 6, 1), valuation_date=datetime(2026, 6, 1))
        failures.append((type(excinfo.value), str(excinfo.value)))
    assert failures[0] == failures[1] == failures[2]
    # Failures are deterministic too.
    for _ in range(2):
        with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
            _p35_call(
                parameter_registry=registry,
                parameter_as_of=datetime(2025, 6, 1),
                data_cutoff_datetime=datetime(2026, 1, 1),
            )


# ---------------------------------------------------------------------------
# Stage 7 — Target 4 technical remediation (T4-1, T4-2, T4-3).
# Synthetic versions are labelled TEST/* and never registered in
# DEFAULT_REGISTRY. No historical dates or financial values are invented; the
# synthetic dates only exercise resolver mechanics.
# ---------------------------------------------------------------------------
def _t4_nested_value():
    return {"K": {"x": [1, 2, {"deep": [3]}], "t": (4, 5)}, "L": [6]}


def _t4_nested_version(key="TEST/NESTED", effective_from=datetime(2026, 1, 1), source=None):
    source = _t4_nested_value() if source is None else source
    return _p35_version(key, effective_from, overrides={"INDUSTRY_TARGET_PE": source})


# --- T4-1: unique version keys ----------------------------------------------
def test_t4_1_duplicate_version_key_is_rejected_at_construction():
    from src.valuation.parameters import ParameterRegistry, ParameterSetVersion

    def version(key, year):
        return ParameterSetVersion("STAGE7_V1", key, datetime(year, 1, 1), ())

    # Same key, different effective dates (the case that used to be hidden).
    with pytest.raises(ValueError, match="Duplicate version_key") as excinfo:
        ParameterRegistry(versions=(version("TEST/V1", 2025), version("TEST/V1", 2026)))
    assert "TEST/V1" in str(excinfo.value)
    # Same key, identical dates.
    with pytest.raises(ValueError, match="Duplicate version_key"):
        ParameterRegistry(versions=(version("TEST/V1", 2025), version("TEST/V1", 2025)))
    # Non-adjacent duplicate among unique keys; all offending keys are reported deterministically.
    with pytest.raises(ValueError, match="Duplicate version_key") as excinfo:
        ParameterRegistry(
            versions=(
                version("TEST/B", 2025), version("TEST/A", 2025), version("TEST/B", 2026),
                version("TEST/C", 2026), version("TEST/A", 2027),
            )
        )
    assert str(excinfo.value).index("'TEST/A'") < str(excinfo.value).index("'TEST/B'")
    assert "TEST/C" not in str(excinfo.value)
    # Undated duplicate of the genesis key is rejected too.
    from src.valuation.parameters import GENESIS_VERSION, live_genesis_parameter_set

    with pytest.raises(ValueError, match="Duplicate version_key"):
        ParameterRegistry(versions=(GENESIS_VERSION, live_genesis_parameter_set()))


def test_t4_1_unique_version_keys_still_resolve_exactly():
    from src.valuation.parameters import (
        DEFAULT_REGISTRY,
        ParameterEffectiveDateEvidenceError,
        ParameterRegistry,
        resolve_parameter_set,
        resolve_parameter_set_as_of,
    )

    registry = _p33_synthetic_registry()
    assert resolve_parameter_set("TEST/V1", registry).effective_from == datetime(2025, 1, 1)
    assert resolve_parameter_set("TEST/V2", registry).effective_from == datetime(2026, 1, 1)
    with pytest.raises(KeyError):
        resolve_parameter_set("TEST/V3", registry)
    # Exact match only: keys differing in case are distinct, not duplicates.
    case_registry = ParameterRegistry(
        versions=(
            _p35_version("TEST/V1", datetime(2025, 1, 1)),
            _p35_version("test/v1", datetime(2026, 1, 1)),
        )
    )
    assert resolve_parameter_set("TEST/V1", case_registry).effective_from == datetime(2025, 1, 1)
    assert resolve_parameter_set("test/v1", case_registry).effective_from == datetime(2026, 1, 1)
    # Default and empty registries remain constructible.
    assert [v.version_key for v in DEFAULT_REGISTRY.versions] == ["STAGE7_V1/GENESIS"]
    assert ParameterRegistry(versions=()).versions == ()
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        resolve_parameter_set_as_of(datetime(2025, 6, 1), registry)


def test_t4_1_registry_versions_are_normalised_to_a_tuple_and_detached_from_caller_list():
    from src.valuation.parameters import ParameterRegistry

    v1 = _p35_version("TEST/V1", datetime(2025, 1, 1))
    v2 = _p35_version("TEST/V2", datetime(2026, 1, 1))
    caller_list = [v1]
    registry = ParameterRegistry(versions=caller_list)
    assert isinstance(registry.versions, tuple)
    # Appending a duplicate key to the caller's list afterwards cannot corrupt the registry.
    caller_list.append(_p35_version("TEST/V1", datetime(2027, 1, 1)))
    assert registry.versions == (v1,)
    assert ParameterRegistry(versions=[v1, v2]).versions == (v1, v2)


# --- T4-2: deep immutability --------------------------------------------------
def test_t4_2_parameter_record_nested_values_are_deeply_immutable_and_detached():
    from src.valuation.parameters import ParameterRecord

    source = _t4_nested_value()
    record = ParameterRecord("TEST.NESTED", source, None, "nested")
    # Detached from the caller's object in both directions.
    source["K"]["x"].append(99)
    source["L"][0] = -1
    source["NEW"] = 1
    assert record.parameter_value == _t4_nested_value()
    value = record.parameter_value
    with pytest.raises(TypeError):
        value["LEAK"] = 1
    # The implementation storage itself must not expose a mutable dict either.
    with pytest.raises(TypeError):
        value._data["LEAK"] = 1
    with pytest.raises(TypeError):
        value["K"]["LEAK"] = 1
    with pytest.raises(TypeError):
        value["K"]["x"][0] = 9
    with pytest.raises(TypeError):
        value["K"]["x"][2]["deep"][0] = 9
    with pytest.raises((AttributeError, TypeError)):
        value["K"]["x"].append(1)
    with pytest.raises((AttributeError, TypeError)):
        value["L"].extend([1])
    with pytest.raises((AttributeError, TypeError)):
        value["K"].update({"z": 1})
    with pytest.raises(TypeError):
        del value["L"]
    assert record.parameter_value == _t4_nested_value()


def test_t4_2_read_behaviour_of_frozen_values_matches_plain_containers():
    from src.valuation.parameters import ParameterRecord

    record = ParameterRecord("TEST.NESTED", _t4_nested_value(), None, "nested")
    value = record.parameter_value
    assert value == _t4_nested_value()
    assert _t4_nested_value() == value
    assert value["K"]["x"] == [1, 2, {"deep": [3]}]
    assert [1, 2, {"deep": [3]}] == value["K"]["x"]
    assert value["K"]["t"] == (4, 5)
    assert value["K"]["x"][2]["deep"][0] == 3
    assert sorted(value) == ["K", "L"]
    assert len(value["K"]["x"]) == 3
    assert dict(value["K"]).keys() == {"x", "t"}
    # Scalars, strings and tuples keep their exact type and value.
    scalar = ParameterRecord("TEST.S", 0.25, None, "scalar")
    text = ParameterRecord("TEST.T", "STAGE7_V1", None, "text")
    pair = ParameterRecord("TEST.P", ("A", "B"), None, "tuple")
    assert scalar.parameter_value == 0.25 and type(scalar.parameter_value) is float
    assert text.parameter_value == "STAGE7_V1"
    assert pair.parameter_value == ("A", "B") and type(pair.parameter_value) is tuple


def test_t4_2_genesis_records_are_deeply_immutable_and_do_not_alias_module_constants():
    from src.valuation import parameters as params

    by_name = {r.parameter_name: r.parameter_value for r in params.GENESIS_VERSION.records}
    assert by_name["INDUSTRY_TARGET_PE"] == {}
    with pytest.raises(TypeError):
        by_name["INDUSTRY_TARGET_PE"]["LEAK"] = 1.0
    assert params.INDUSTRY_TARGET_PE == {}
    live = {r.parameter_name: r.parameter_value for r in params.live_genesis_parameter_set().records}
    with pytest.raises(TypeError):
        live["INDUSTRY_TARGET_PE"]["LEAK"] = 1.0
    assert params.INDUSTRY_TARGET_PE == {}
    assert by_name["PROBABILITY_EVIDENCE_FAMILIES"] == params.PROBABILITY_EVIDENCE_FAMILIES
    assert len(params.GENESIS_VERSION.records) == 59


def test_t4_2_parameter_set_version_records_cannot_be_replaced_through_caller_list():
    from src.valuation.parameters import ParameterRecord, ParameterSetVersion

    records = [ParameterRecord("TEST.A", 1.0, None, "a")]
    version = ParameterSetVersion("STAGE7_V1", "TEST/LIST", datetime(2026, 1, 1), records)
    assert isinstance(version.records, tuple)
    records.append(ParameterRecord("TEST.B", 2.0, None, "b"))
    assert [r.parameter_name for r in version.records] == ["TEST.A"]


def test_t4_2_consumed_values_nested_mutation_is_blocked_and_detached():
    import dataclasses

    from src.valuation.parameters import consume_parameter_set

    source = _t4_nested_value()
    families = ["FUNDAMENTAL_DIRECTION", "FORECAST_DIRECTION"]
    version = _p35_version(
        "TEST/NESTED", datetime(2026, 1, 1),
        overrides={"INDUSTRY_TARGET_PE": source, "PROBABILITY_EVIDENCE_FAMILIES": families},
    )
    consumed = consume_parameter_set(version)
    # Later mutation of the caller's objects reaches neither the version nor the consumed values.
    source["K"]["x"].append(99)
    families.append("INJECTED")
    expected = _t4_nested_value()
    assert consumed.values["INDUSTRY_TARGET_PE"] == expected
    assert {r.parameter_name: r.parameter_value for r in version.records}["INDUSTRY_TARGET_PE"] == expected
    assert consumed.probability_evidence_families == ("FUNDAMENTAL_DIRECTION", "FORECAST_DIRECTION")
    assert list(consumed.values["PROBABILITY_EVIDENCE_FAMILIES"]) == [
        "FUNDAMENTAL_DIRECTION", "FORECAST_DIRECTION",
    ]
    # Writes at every nesting level are rejected.
    with pytest.raises(TypeError):
        consumed.values["TOP"] = 1
    with pytest.raises(TypeError):
        consumed.values["INDUSTRY_TARGET_PE"]["LEAK"] = 1.0
    with pytest.raises(TypeError):
        consumed.values["INDUSTRY_TARGET_PE"]["K"]["LEAK"] = 1.0
    with pytest.raises(TypeError):
        consumed.values["INDUSTRY_TARGET_PE"]["K"]["x"][0] = 9
    with pytest.raises((AttributeError, TypeError)):
        consumed.values["INDUSTRY_TARGET_PE"]["K"]["x"].append(9)
    with pytest.raises((AttributeError, TypeError)):
        consumed.values["PROBABILITY_EVIDENCE_FAMILIES"].append("INJECTED")
    with pytest.raises(TypeError):
        consumed.scenario_weights["bear"] = 1.0
    with pytest.raises(dataclasses.FrozenInstanceError):
        consumed.values = {}
    assert consumed.values["INDUSTRY_TARGET_PE"] == expected
    assert consumed.snapshot()["INDUSTRY_TARGET_PE"] == expected


def test_t4_2_snapshot_is_plain_serializable_and_independent_of_consumed_state():
    import json

    from src.valuation.parameters import consume_parameter_set, live_genesis_parameter_set

    consumed = consume_parameter_set(_t4_nested_version())
    snapshot = consumed.snapshot()
    nested = snapshot["INDUSTRY_TARGET_PE"]
    # Plain, mutable, JSON-compatible containers (shape of the audit payload preserved).
    assert type(nested) is dict and type(nested["K"]) is dict
    assert type(nested["K"]["x"]) is list and type(nested["K"]["x"][2]) is dict
    assert type(nested["K"]["t"]) is tuple
    assert nested == _t4_nested_value()
    json.dumps(snapshot, sort_keys=True)
    # Mutating the snapshot at any depth cannot alter the consumed values or later snapshots.
    nested["LEAK"] = 1.0
    nested["K"]["x"].append("LEAK")
    nested["K"]["x"][2]["deep"].append("LEAK")
    snapshot["SCENARIO_WEIGHTS.bear"] = 99.0
    assert consumed.values["INDUSTRY_TARGET_PE"] == _t4_nested_value()
    again = consumed.snapshot()
    assert again["INDUSTRY_TARGET_PE"] == _t4_nested_value()
    assert again["SCENARIO_WEIGHTS.bear"] == 0.20
    assert again is not consumed.snapshot()
    # Genesis snapshot is unchanged in content.
    assert consume_parameter_set(live_genesis_parameter_set()).snapshot() == _p33_snapshot()


def test_t4_2_frozen_values_survive_deepcopy_and_stay_immutable():
    import copy

    from src.valuation.parameters import ParameterRecord

    record = ParameterRecord("TEST.NESTED", _t4_nested_value(), None, "nested")
    clone = copy.deepcopy(record)
    assert clone == record
    assert clone.parameter_value is not record.parameter_value
    with pytest.raises(TypeError):
        clone.parameter_value["K"]["x"][0] = 9
    version = _t4_nested_version()
    version_clone = copy.deepcopy(version)
    assert version_clone == version


def test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged():
    baseline = _p35_call(
        parameter_registry=_p35_registry(_p35_version("TEST/BASE", datetime(2026, 1, 1))),
        parameter_version_key="TEST/BASE",
    )
    registry = _p35_registry(_t4_nested_version())
    result = _p35_call(parameter_registry=registry, parameter_version_key="TEST/NESTED")
    snapshot = result.metadata["parameter_snapshot"]
    assert snapshot["INDUSTRY_TARGET_PE"] == _t4_nested_value()
    assert type(snapshot["INDUSTRY_TARGET_PE"]) is dict
    assert "INDUSTRY_TARGET_PE" in result.metadata["parameter_consumption"]["recorded_not_consumed_names"]
    # A recorded-but-unconsumed nested value does not alter the valuation.
    assert result.valuation_status == baseline.valuation_status
    assert result.expected_fair_value == baseline.expected_fair_value
    assert result.valuation_confidence == baseline.valuation_confidence
    # Mutating the returned audit payload cannot affect a later run or the registry.
    snapshot["INDUSTRY_TARGET_PE"]["K"]["x"].append("LEAK")
    snapshot["INDUSTRY_TARGET_PE"]["LEAK"] = 1.0
    again = _p35_call(parameter_registry=registry, parameter_version_key="TEST/NESTED")
    assert again.metadata["parameter_snapshot"]["INDUSTRY_TARGET_PE"] == _t4_nested_value()


# --- T4-3: resolver regression coverage -------------------------------------
def test_t4_3_as_of_resolution_is_independent_of_tuple_order_for_every_permutation():
    import itertools

    from src.valuation.parameters import ParameterEffectiveDateEvidenceError, ParameterRegistry, resolve_parameter_set_as_of

    old = _p35_version("TEST/OLD", datetime(2025, 1, 1))
    mid = _p35_version("TEST/MID", datetime(2025, 6, 1))
    new = _p35_version("TEST/NEW", datetime(2026, 1, 1))
    undated = _p35_version("TEST/UNDATED", None)
    as_of_instants = (
        datetime(2025, 3, 1), datetime(2025, 6, 1), datetime(2025, 12, 31),
        datetime(2026, 1, 1), datetime(2030, 1, 1), datetime(2024, 1, 1),
    )
    for ordering in itertools.permutations((old, mid, new, undated)):
        registry = ParameterRegistry(versions=ordering)
        failures = []
        for as_of in as_of_instants:
            with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable") as excinfo:
                resolve_parameter_set_as_of(as_of, registry)
            failures.append((type(excinfo.value), str(excinfo.value)))
        assert len(set(failures)) == 1


def test_t4_3_unverified_effective_dates_fail_closed_in_every_registry_order():
    import itertools

    from src.valuation.parameters import ParameterEffectiveDateEvidenceError, ParameterRegistry, resolve_parameter_set_as_of

    older = _p35_version("TEST/OLDER", datetime(2024, 1, 1))
    tie_a = _p35_version("TEST/TIE_A", datetime(2025, 1, 1))
    tie_b = _p35_version("TEST/TIE_B", datetime(2025, 1, 1))
    # Construction accepts unique keys, but dates alone cannot establish
    # historical eligibility or justify an ambiguity determination.
    for ordering in itertools.permutations((older, tie_a, tie_b)):
        registry = ParameterRegistry(versions=ordering)
        with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
            resolve_parameter_set_as_of(datetime(2025, 6, 1), registry)
        with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
            resolve_parameter_set_as_of(datetime(2024, 6, 1), registry)


def test_t4_3_legacy_genesis_path_is_unchanged_by_immutability_and_uniqueness_changes():
    result = _p35_call()
    selection = result.metadata["parameter_selection"]
    assert selection["mode"] == "FIXED_GENESIS_LEGACY"
    assert selection["point_in_time_selection_applied"] is False
    assert selection["module_constants_modified_since_import"] is False
    assert result.metadata["parameter_set_version"] == "STAGE7_V1/GENESIS"
    assert result.metadata["parameter_snapshot"] == _p33_snapshot()
    assert type(result.metadata["parameter_snapshot"]["INDUSTRY_TARGET_PE"]) is dict
    # The undated genesis set still never stands in for history.
    with pytest.raises(LookupError, match="R8"):
        _p35_call(parameter_as_of=datetime(2026, 1, 1))


def test_t4_3_timestamp_governance_unchanged_with_deeply_immutable_versions():
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError

    registry = _p35_registry(
        _t4_nested_version("TEST/V1", datetime(2025, 1, 1)),
        _t4_nested_version("TEST/V2", datetime(2026, 1, 1)),
    )
    governing, source = ValuationEngine._resolve_parameter_governing_timestamp(
        registry, None, datetime(2025, 6, 1)
    )
    # Timestamp governance preserves the caller's representation; normalization
    # is applied at the comparison/selection boundary, not by this helper.
    assert governing == datetime(2025, 6, 1)
    assert source == "EFFECTIVE_DATA_CUTOFF"
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        _p35_call(
            parameter_registry=registry, data_cutoff_datetime=datetime(2025, 6, 1), valuation_date=datetime(2026, 6, 1)
        )
    with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
        _p35_call(
            parameter_registry=registry,
            parameter_as_of=datetime(2025, 6, 1),
            data_cutoff_datetime=datetime(2026, 1, 1),
        )
    with pytest.raises(LookupError, match="as-of instant"):
        _p35_call(
            parameter_registry=registry,
            forecast_result=_d9_forecast_without_cutoff(),
            valuation_date=datetime(2025, 6, 1),
        )


def test_t4_3_as_of_selection_normalizes_equivalent_timezone_instants():
    from datetime import timedelta

    from src.valuation.parameters import ParameterEffectiveDateEvidenceError, normalize_datetime, resolve_parameter_set_as_of

    # Synthetic TEST/* instant only; this does not assert a real parameter vintage.
    effective_from = datetime(2025, 1, 1, 3, tzinfo=timezone(timedelta(hours=3)))
    as_of = datetime(2025, 1, 1, tzinfo=timezone.utc)
    version = _p35_version("TEST/TZ_EQUIVALENT", effective_from)

    assert normalize_datetime(effective_from) == normalize_datetime(as_of)
    for equivalent_instant in (effective_from, as_of):
        with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
            resolve_parameter_set_as_of(equivalent_instant, _p35_registry(version))


def test_t4_4_parameter_effective_from_rejects_values_outside_datetime_contract():
    from src.valuation.parameters import ParameterRecord

    with pytest.raises(TypeError, match="effective_from must be a datetime or None"):
        _p35_version("TEST/INVALID_EFFECTIVE_FROM", "2025-01-01T00:00:00Z")

    with pytest.raises(TypeError, match="effective_from must be a datetime or None"):
        ParameterRecord(
            parameter_name="TEST_PARAMETER",
            parameter_value=1.0,
            effective_from=20250101,
            description="Synthetic test record.",
        )


@pytest.mark.parametrize("values", ([7.0], [7.0, None], [None], ["bad"]))
def test_nonempty_historical_pe_values_are_rejected_at_engine_boundary(values):
    with pytest.raises(UnsupportedHistoricalPEInputError, match="historical_pe_values is unsupported in Stage 7 V1"):
        ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=values,
        )


@pytest.mark.parametrize("values", (None, []))
def test_absent_historical_pe_values_remain_allowed_and_fail_closed(values):
    result = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        historical_pe_values=values,
    )
    assert result.valuation_status == "INSUFFICIENT_DATA"
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.expected_fair_value is None
    assert all(scenario.target_pe is None for scenario in result.scenarios.values())


def test_identity_validation_precedes_unsupported_historical_pe_rejection():
    with pytest.raises(ValueError, match="forecast company_id does not match"):
        ValuationEngine().calculate_valuation(
            2, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=[7.0],
        )


def test_industry_arrays_remain_non_authoritative_without_historical_pe():
    baseline = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
    )
    with_industry = ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        industry_forward_pe_values=[2.0, 80.0],
        industry_ttm_pe_values=[1.0, 100.0],
    )
    for field in (
        "valuation_status", "valuation_confidence", "valuation_risk_level",
        "expected_fair_value", "margin_of_safety_pct", "target_pe_source",
    ):
        assert getattr(with_industry, field) == getattr(baseline, field)
    assert with_industry.industry_forward_pe_median is None
    assert with_industry.industry_ttm_pe_median is None
    assert with_industry.industry_peer_count == 0
    assert all(scenario.target_pe is None for scenario in with_industry.scenarios.values())


def _synthetic_historical_pe_envelope(**overrides):
    # Synthetic timestamps and refs exercise contract mechanics only; they are
    # not authentic evidence and do not establish historical point-in-time truth.
    envelope = {
        "kind": "TTM",
        "company_id": 1,
        "financial_period_id": 101,
        "financial_period_ref": "synthetic-period-202",
        "financial_period_end_jalali": [1404, 9, 30],
        "market_observation_date_jalali": (1404, 10, 2),
        "eps_source_ref": "synthetic-eps-source",
        "market_source_ref": "synthetic-market-source",
        "source_version_ref": "synthetic-version-1",
        "source_revision_ref": "synthetic-revision-1",
        "eps_publication_at": "2025-12-01T10:00:00+03:30",
        "eps_available_at": "2025-12-01T10:30:00+03:30",
        "market_publication_at": "2025-12-02T09:00:00+03:30",
        "market_available_at": "2025-12-02T09:15:00+03:30",
        "analysis_cutoff": "2026-01-01T03:30:00+03:30",
    }
    envelope.update(overrides)
    return envelope


def _run_historical_envelopes(envelopes, **kwargs):
    return ValuationEngine().calculate_valuation(
        1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        historical_pe_observation_envelopes=envelopes,
        **kwargs,
    )


def test_structural_ttm_envelope_is_recorded_without_valuation_eligibility():
    result = _run_historical_envelopes([_synthetic_historical_pe_envelope()])

    provenance = result.metadata["historical_pe_observation_provenance"]
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.historical_median_pe is None
    assert all(scenario.target_pe is None for scenario in result.scenarios.values())
    assert provenance["status"] == "STRUCTURALLY_VALIDATED_REQUEST_BOUND_NOT_AUTHENTICATED"
    assert provenance["accepted_count"] == 1
    assert provenance["point_in_time_claim"] is False
    assert provenance["valuation_eligible"] is False


def test_structural_forward_envelope_reuses_forecast_ref_contract():
    envelope = _synthetic_historical_pe_envelope(
        kind="FORWARD",
        forecast_version_ref="synthetic-forecast-v1",
        forecast_input_refs=[{
            "fact_key": "EPS",
            "report_version_id": 17,
            "available_at": "2025-12-03T00:00:00Z",
            "source_refs": ["synthetic-fact-ref"],
        }],
    )

    result = _run_historical_envelopes([envelope])

    assert result.metadata["historical_pe_observation_provenance"]["valuation_eligible"] is False
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.historical_median_pe is None


def test_historical_envelope_binds_company_period_and_effective_cutoff():
    envelope = _synthetic_historical_pe_envelope()
    with pytest.raises(HistoricalPEObservationContractError, match="financial_period_id.*valuation period_id"):
        _run_historical_envelopes([dict(envelope, financial_period_id=202)])
    with pytest.raises(HistoricalPEObservationContractError, match="company_id.*valuation company_id"):
        _run_historical_envelopes([dict(envelope, company_id=2)])
    with pytest.raises(HistoricalPEObservationContractError, match="analysis_cutoff.*effective valuation request"):
        _run_historical_envelopes([dict(envelope, analysis_cutoff="2025-12-31T23:59:00Z")])

    # Synthetic equivalent instants confirm UTC normalization without making
    # any claim about source authenticity or historical point-in-time truth.
    equivalent = dict(envelope, analysis_cutoff="2026-01-01T00:00:00Z")
    result = _run_historical_envelopes([equivalent])
    provenance = result.metadata["historical_pe_observation_provenance"]
    assert provenance["financial_period_id"] == 101
    assert provenance["analysis_cutoff"] == "2026-01-01T00:00:00+00:00"
    assert provenance["status"] == "STRUCTURALLY_VALIDATED_REQUEST_BOUND_NOT_AUTHENTICATED"
    assert result.target_pe_source == "INSUFFICIENT_DATA"
    assert result.historical_median_pe is None
    assert all(scenario.target_pe is None for scenario in result.scenarios.values())


def test_historical_envelope_uses_explicit_cutoff_before_forecast_cutoff():
    envelope = _synthetic_historical_pe_envelope(analysis_cutoff="2025-12-31T20:30:00Z")
    result = _run_historical_envelopes(
        [envelope], data_cutoff_datetime=datetime(2025, 12, 31, 20, 30, tzinfo=timezone.utc),
    )
    assert result.metadata["historical_pe_observation_provenance"]["analysis_cutoff"] == "2025-12-31T20:30:00+00:00"


def test_historical_envelope_requires_effective_cutoff_when_both_sources_missing():
    forecast = make_forecast()
    forecast.data_cutoff_datetime = None
    with pytest.raises(HistoricalPEObservationContractError, match="data_cutoff_datetime.*required"):
        ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, forecast,
            historical_pe_observation_envelopes=[_synthetic_historical_pe_envelope()],
        )


@pytest.mark.parametrize("missing", ("source_version_ref", "market_available_at"))
def test_historical_envelope_rejects_missing_required_fields(missing):
    envelope = _synthetic_historical_pe_envelope()
    del envelope[missing]
    with pytest.raises(HistoricalPEObservationContractError, match=missing):
        _run_historical_envelopes([envelope])


def test_historical_envelope_rejects_availability_after_cutoff():
    envelope = _synthetic_historical_pe_envelope(market_available_at="2026-01-01T00:00:01Z")
    with pytest.raises(HistoricalPEObservationContractError, match="market_available_at.*analysis_cutoff"):
        _run_historical_envelopes([envelope])


def test_historical_envelope_rejects_publication_after_availability():
    envelope = _synthetic_historical_pe_envelope(
        eps_publication_at="2025-12-02T00:00:00Z",
        eps_available_at="2025-12-01T23:00:00Z",
    )
    with pytest.raises(HistoricalPEObservationContractError, match="eps_publication_at.*eps_available_at"):
        _run_historical_envelopes([envelope])


def test_forward_envelope_rejects_forecast_ref_after_cutoff():
    envelope = _synthetic_historical_pe_envelope(
        kind="FORWARD",
        forecast_version_ref="synthetic-forecast-v1",
        forecast_input_refs=[{"fact_key": "EPS", "available_at": "2026-01-01T00:00:01Z"}],
    )
    with pytest.raises(HistoricalPEObservationContractError, match="forecast_input_refs.*after the valuation cutoff"):
        _run_historical_envelopes([envelope])


@pytest.mark.parametrize("missing", ("forecast_version_ref", "forecast_input_refs"))
def test_forward_envelope_requires_forecast_references(missing):
    envelope = _synthetic_historical_pe_envelope(kind="FORWARD")
    if missing == "forecast_input_refs":
        envelope["forecast_version_ref"] = "synthetic-forecast-v1"
    with pytest.raises(HistoricalPEObservationContractError, match=missing):
        _run_historical_envelopes([envelope])


def test_historical_envelope_rejects_mixed_company_and_cutoff_batches():
    first = _synthetic_historical_pe_envelope()
    mixed_company = _synthetic_historical_pe_envelope(financial_period_id=203, company_id=2)
    with pytest.raises(HistoricalPEObservationContractError, match="company_id"):
        _run_historical_envelopes([first, mixed_company])

    second = _synthetic_historical_pe_envelope(
        financial_period_id=101,
        analysis_cutoff="2025-12-30T23:59:00+03:30",
    )
    with pytest.raises(HistoricalPEObservationContractError, match="analysis_cutoff.*effective valuation request"):
        _run_historical_envelopes([first, second])


def test_historical_envelope_rejects_duplicate_identity_without_deduplicating():
    envelope = _synthetic_historical_pe_envelope()
    with pytest.raises(HistoricalPEObservationContractError, match="duplicates an envelope identity"):
        _run_historical_envelopes([envelope, dict(envelope)])


def test_absent_historical_envelopes_preserve_insufficient_data_behavior():
    for envelopes in (None, []):
        result = _run_historical_envelopes(envelopes)
        assert result.target_pe_source == "INSUFFICIENT_DATA"
        assert result.historical_median_pe is None
        assert all(scenario.target_pe is None for scenario in result.scenarios.values())
        assert result.metadata["historical_pe_observation_provenance"]["status"] == "NO_OBSERVATION_ENVELOPES"


def test_historical_envelopes_do_not_bypass_legacy_numeric_pe_guard():
    with pytest.raises(UnsupportedHistoricalPEInputError):
        _run_historical_envelopes([_synthetic_historical_pe_envelope()], historical_pe_values=[7.0])


def test_historical_envelope_metadata_is_detached_from_caller_mutation():
    refs = [{"fact_key": "EPS", "available_at": "2025-12-03T00:00:00Z", "source_refs": ["before"]}]
    envelope = _synthetic_historical_pe_envelope(
        kind="FORWARD", forecast_version_ref="synthetic-forecast-v1", forecast_input_refs=refs,
    )
    result = _run_historical_envelopes([envelope])
    provenance = result.metadata["historical_pe_observation_provenance"]

    envelope["source_version_ref"] = "mutated"
    refs[0]["source_refs"].append("after")
    envelope["forecast_input_refs"].append({"fact_key": "OTHER", "available_at": "2025-12-03T00:00:00Z"})

    assert provenance["envelopes"][0]["source_version_ref"] == "synthetic-version-1"
    assert provenance["envelopes"][0]["forecast_input_refs"][0]["source_refs"] == ("before",)
    assert len(provenance["envelopes"][0]["forecast_input_refs"]) == 1


def test_industry_arrays_remain_non_authoritative_with_historical_envelope():
    envelope = [_synthetic_historical_pe_envelope()]
    baseline = _run_historical_envelopes(envelope)
    with_industry = _run_historical_envelopes(
        envelope, industry_forward_pe_values=[1.0, 5000.0], industry_ttm_pe_values=[0.5, 7000.0],
    )
    assert with_industry.target_pe_source == baseline.target_pe_source == "INSUFFICIENT_DATA"
    assert with_industry.historical_median_pe is None
    assert all(scenario.target_pe is None for scenario in with_industry.scenarios.values())


# S7-IMPLEMENT-068: parameter version identity integrity.
def test_parameter_set_version_rejects_blank_identity_and_invalid_records():
    from src.valuation.parameters import ParameterSetVersion, GENESIS_VERSION

    with pytest.raises(ValueError, match="model_version"):
        ParameterSetVersion("", "TEST/V1", None, GENESIS_VERSION.records)
    with pytest.raises(ValueError, match="version_key"):
        ParameterSetVersion("STAGE7_V1", " ", None, GENESIS_VERSION.records)
    with pytest.raises(TypeError, match="ParameterRecord"):
        ParameterSetVersion("STAGE7_V1", "TEST/V1", None, (object(),))


# S1 — material parameter changes require immutable, independently keyed versions.
@pytest.mark.parametrize(
    "field,new_value",
    (
        ("parameter_value", -50.0),
        ("unit", "ratio-v2"),
        ("formula", "threshold-method-v2"),
        ("bounds", (-50.0, 10.0)),
        ("constraints", {"minimum": -50.0, "maximum": 10.0}),
        ("source", "approved-source-v2"),
        ("extraction_method", "reviewed-mapping-v2"),
        ("effective_from", datetime(2026, 1, 1)),
        ("effective_until", datetime(2027, 1, 1)),
        ("semantic_context", {"interpretation": "revised"}),
    ),
)
def test_s1_each_material_record_change_requires_a_new_registry_version_key(field, new_value):
    from dataclasses import replace

    from src.valuation.parameters import ParameterVersionConflictError

    parameter_name = "VALUATION_THRESHOLDS.expensive_base_upside"
    original = _p35_version("TEST/S1/V1", datetime(2025, 1, 1))
    changed = _p35_version(
        "TEST/S1/V2",
        datetime(2025, 1, 1),
        record_updates={parameter_name: {field: new_value}},
    )
    registry = _p35_registry(original)
    original_fingerprint = original.material_fingerprint

    same_key_change = replace(changed, version_key=original.version_key)
    with pytest.raises(ParameterVersionConflictError, match="cannot be reused"):
        registry.register_version(same_key_change)

    published = registry.register_version(changed)
    assert [item.version_key for item in registry.versions] == ["TEST/S1/V1"]
    assert [item.version_key for item in published.versions] == ["TEST/S1/V1", "TEST/S1/V2"]
    assert original.material_fingerprint == original_fingerprint
    assert changed.material_fingerprint != original_fingerprint


@pytest.mark.parametrize(
    "field,value",
    (
        ("model_version", "STAGE7_V2"),
        ("effective_from", datetime(2026, 1, 1)),
        ("effective_until", datetime(2027, 1, 1)),
    ),
)
def test_s1_version_level_model_and_effective_interval_changes_are_material(field, value):
    from dataclasses import replace

    from src.valuation.parameters import ParameterVersionConflictError

    original = _p35_version(
        "TEST/S1/V1", datetime(2025, 1, 1), effective_until=datetime(2026, 12, 31)
    )
    changed = replace(original, version_key="TEST/S1/V2", **{field: value})
    registry = _p35_registry(original)
    with pytest.raises(ParameterVersionConflictError, match="cannot be reused"):
        registry.register_version(replace(changed, version_key=original.version_key))
    assert registry.register_version(changed).versions[-1].material_fingerprint != original.material_fingerprint


def test_s1_identical_registration_is_a_deterministic_noop_and_metadata_updates_are_audited(monkeypatch):
    from src.valuation.parameters import ParameterRegistry

    _install_test_only_target_pe(monkeypatch)
    version = _p35_version("TEST/S1/METADATA", None)
    parameter_name = "VALUATION_THRESHOLDS.expensive_base_upside"
    original_description = next(
        record.description for record in version.records if record.parameter_name == parameter_name
    )
    registry = ParameterRegistry(versions=(version,))
    assert registry.register_version(version) is registry

    before = _p35_call(parameter_registry=registry, parameter_version_key=version.version_key)
    updated = registry.update_descriptive_metadata(
        version.version_key,
        parameter_name,
        "Reviewed display description only.",
        actor="test-reviewer",
        reason="Corrected wording without changing parameter meaning.",
        recorded_at=datetime(2026, 12, 15, tzinfo=timezone.utc),
    )
    updated_version = updated.versions[0]
    after = _p35_call(parameter_registry=updated, parameter_version_key=version.version_key)

    assert registry.versions[0] is version
    assert next(
        record.description for record in version.records if record.parameter_name == parameter_name
    ) == original_description
    assert next(
        record.description for record in updated_version.records if record.parameter_name == parameter_name
    ) == "Reviewed display description only."
    assert updated_version.version_key == version.version_key
    assert updated_version.material_fingerprint == version.material_fingerprint
    assert updated.metadata_audit[-1].previous_description == original_description
    assert updated.metadata_audit[-1].new_description == "Reviewed display description only."
    assert updated.metadata_audit[-1].actor == "test-reviewer"
    assert updated.metadata_audit[-1].reason.startswith("Corrected wording")
    assert updated.metadata_audit[-1].recorded_at == datetime(2026, 12, 15, tzinfo=timezone.utc)
    assert after.metadata["parameter_selection"]["version_key"] == version.version_key
    assert after.metadata["parameter_selection"]["material_fingerprint"] == before.metadata["parameter_selection"]["material_fingerprint"]
    assert after.expected_fair_value == before.expected_fair_value
    assert after.valuation_status == before.valuation_status
    assert updated.update_descriptive_metadata(
        version.version_key,
        parameter_name,
        "Reviewed display description only.",
        actor="test-reviewer",
        reason="No-op check.",
        recorded_at=datetime(2026, 12, 15, tzinfo=timezone.utc),
    ) is updated


def test_s1_canonical_identity_is_order_independent_and_rejects_unknown_objects():
    from dataclasses import replace

    from src.valuation.parameters import ParameterIdentityError

    first = _p35_version(
        "TEST/S1/ORDER-A", datetime(2025, 1, 1),
        overrides={"INDUSTRY_TARGET_PE": {"A": 1.0, "B": {"x": [2, 3]}}},
    )
    second = _p35_version(
        "TEST/S1/ORDER-B", datetime(2025, 1, 1),
        overrides={"INDUSTRY_TARGET_PE": {"B": {"x": [2, 3]}, "A": 1.0}},
    )
    assert first.material_identity() == second.material_identity()
    assert first.material_fingerprint == second.material_fingerprint

    bad_records = tuple(
        replace(record, semantic_context=object())
        if record.parameter_name == "VALUATION_THRESHOLDS.expensive_base_upside"
        else record
        for record in first.records
    )
    with pytest.raises(ParameterIdentityError, match="Unsupported parameter identity type"):
        replace(first, records=bad_records)


def test_s1_engine_provenance_identifies_the_exact_material_version(monkeypatch):
    _install_test_only_target_pe(monkeypatch)
    first = _p35_version("TEST/S1/ENGINE-V1", None)
    second = _p35_version(
        "TEST/S1/ENGINE-V2",
        None,
        overrides={"VALUATION_THRESHOLDS.expensive_base_upside": -50.0},
    )
    registry = _p35_registry(first, second)

    first_result = _p35_call(parameter_registry=registry, parameter_version_key=first.version_key)
    second_result = _p35_call(parameter_registry=registry, parameter_version_key=second.version_key)

    assert first_result.valuation_status == "EXPENSIVE"
    assert second_result.valuation_status == "FAIR"
    assert first_result.metadata["parameter_selection"]["version_key"] == first.version_key
    assert second_result.metadata["parameter_selection"]["version_key"] == second.version_key
    assert first_result.metadata["parameter_selection"]["material_fingerprint"] == first.material_fingerprint
    assert second_result.metadata["parameter_selection"]["material_fingerprint"] == second.material_fingerprint
    assert first_result.metadata["parameter_selection"]["material_fingerprint"] != second_result.metadata["parameter_selection"]["material_fingerprint"]


def test_s1_as_of_selection_remains_fail_closed_with_version_intervals():
    from src.valuation.parameters import ParameterEffectiveDateEvidenceError, resolve_parameter_set_as_of

    version = _p35_version(
        "TEST/S1/AS-OF",
        datetime(2025, 1, 1),
        effective_until=datetime(2027, 1, 1),
    )
    with pytest.raises(ParameterEffectiveDateEvidenceError, match="no approved, traceable"):
        resolve_parameter_set_as_of(datetime(2026, 1, 1), _p35_registry(version))

