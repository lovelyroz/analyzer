"""Interface tests that run the real Stage 7 -> Stage 9 service path.

Unlike ``test_jalali_orchestration_passes_stage7_result_to_stage9`` these tests
do NOT monkeypatch ``calculate_valuation_as_of_jalali``: the real
``select_market_price_as_of`` query, the real ``ValuationEngine`` and the real
``DecisionEngine`` run against an in-memory SQLite database.

Scope limits (deliberate):
* The Stage 8 ``MarketSignalResult`` is supplied by the test, exactly as the
  production contract requires of the caller. These tests therefore prove the
  Stage 7 -> Stage 9 hand-off and the treatment of caller-supplied market
  evidence, not that Stage 8 is produced from the database.
* Nothing here asserts a particular recommendation; decision rules are covered
  by ``test_stage9_decision.py``.
"""

from datetime import datetime, timezone
from decimal import Decimal

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from src.core.database import Base
from src.decision import service as decision_service
from src.decision.engine import DecisionEngine
from src.forecast.schema import (
    CompanyForecastResult,
    ScenarioForecastResult,
    SingleForecastChain,
)
from src.market.schema import MarketSignalResult
from src.models.entity import Company, Industry
from src.models.market import MarketDaily
from src.scoring.schema import FundamentalScoreResult
from src.valuation.engine import HistoricalPEObservationContractError, UnsupportedHistoricalPEInputError
from src.valuation.service import MarketPriceUnavailableError

PERIOD_ID = 101
AS_OF = (1405, 2, 11)


def _utc_now_naive():
    return datetime.now(timezone.utc).replace(tzinfo=None)


@pytest.fixture
def db():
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


def _forecast(company_id, eps=(150.0, 180.0, 210.0)):
    bear, base, bull = eps
    return CompanyForecastResult(
        company_id=company_id,
        forecast_period_id=PERIOD_ID,
        data_cutoff_datetime=datetime(2026, 1, 1),
        industry_code="PETROCHEMICAL",
        scenario_forecasts=ScenarioForecastResult(
            bear=SingleForecastChain(1000.0, 200.0, bear, bear),
            base=SingleForecastChain(1200.0, 240.0, base, base),
            bull=SingleForecastChain(1400.0, 280.0, bull, bull),
        ),
        forecast_method="DRIVER_BASED",
        model_version="V1.0",
        calculation_timestamp=datetime(2026, 1, 1),
    )


def _fundamental(company_id, score=85):
    return FundamentalScoreResult(
        company_id=company_id,
        period_id=PERIOD_ID,
        overall_score=score,
        category_scores={},
        kpi_scores=[],
        calculation_timestamp=_utc_now_naive(),
    )


def _market(company_id, trend="UPTREND", momentum="POSITIVE", liquidity="NORMAL", quality="VALID"):
    return MarketSignalResult(
        company_id=company_id,
        as_of_date=AS_OF,  # Jalali (year, month, day); not an execution timestamp
        trend_state=trend,
        momentum_state=momentum,
        liquidity_state=liquidity,
        relative_strength_industry="INDUSTRY_OUTPERFORMING",
        relative_strength_market="MARKET_UNDERPERFORMING",
        market_data_quality=quality,
    )


def _price_row(company_id, date, adjusted_close):
    year, month, day = date
    return MarketDaily(
        company_id=company_id,
        jalali_year=year,
        jalali_month=month,
        jalali_day=day,
        close_price=Decimal(adjusted_close),
        adjusted_close=Decimal(adjusted_close),
        source="CSV_PROVIDER",
    )


def _run(session, company_id, market=None, forecast=None, valuation_options=None):
    return decision_service.calculate_decision_as_of_jalali(
        session,
        forecast or _forecast(company_id),
        AS_OF,
        _fundamental(company_id),
        market or _market(company_id),
        valuation_options={} if valuation_options is None else valuation_options,
    )


def _historical_envelope(company_id, **overrides):
    # Synthetic contract fixture only; it does not authenticate sources or
    # establish full historical point-in-time truth.
    envelope = {
        "kind": "TTM",
        "company_id": company_id,
        "financial_period_id": PERIOD_ID,
        "financial_period_ref": "synthetic-period",
        "financial_period_end_jalali": [1404, 9, 30],
        "market_observation_date_jalali": [1404, 10, 2],
        "eps_source_ref": "synthetic-eps",
        "market_source_ref": "synthetic-market",
        "source_version_ref": "synthetic-version",
        "source_revision_ref": "synthetic-revision",
        "eps_publication_at": "2025-12-01T10:00:00Z",
        "eps_available_at": "2025-12-01T10:30:00Z",
        "market_publication_at": "2025-12-02T09:00:00Z",
        "market_available_at": "2025-12-02T09:15:00Z",
        "analysis_cutoff": "2026-01-01T00:00:00Z",
    }
    envelope.update(overrides)
    return envelope


def test_real_service_path_preserves_stage5_eps_and_market_provenance(db):
    session, company_id = db
    session.add(_price_row(company_id, (1405, 2, 10), "1000.00"))
    session.flush()
    forecast = _forecast(company_id)
    forecast.assumptions.update({
        "input_refs": [{
            "fact_key": "EPS",
            "report_version_id": 7,
            "available_at": "2025-12-01T00:00:00+00:00",
            "source": "CODAL",
        }],
        "data_cutoff_source": "CALLER_SUPPLIED",
    })

    result = _run(session, company_id, forecast=forecast)

    valuation, decision = result.valuation, result.decision
    assert valuation.valuation_status == "INSUFFICIENT_DATA"
    assert valuation.target_pe_source == "INSUFFICIENT_DATA"
    assert valuation.expected_fair_value is None
    assert all(scenario.target_pe is None for scenario in valuation.scenarios.values())
    assert [valuation.scenarios[name].eps_forecast for name in ("bear", "base", "bull")] == [150.0, 180.0, 210.0]
    assert valuation.current_price == 1000.0
    assert valuation.market_price_jalali_date == (1405, 2, 10)
    observation = valuation.metadata["market_price_observation"]
    assert observation["calendar"] == "JALALI"
    assert observation["as_of_jalali_date"] == AS_OF
    assert observation["source_jalali_date"] == (1405, 2, 10)
    assert observation["date_alert"] == (
        "WARNING:MARKET_PRICE_DATE_MISMATCH:SELECTED=1405-02-10:ANALYSIS=1405-02-11"
    )
    assert observation["date_alert"] in valuation.alerts
    assert observation["source"] == "CSV_PROVIDER"
    input_provenance = valuation.metadata["forecast_input_provenance"]
    assert input_provenance["status"] == "DECLARED_REFS_VERIFIED_COVERAGE_UNPROVEN"
    assert input_provenance["accepted_fact_keys"] == ["EPS"]
    assert input_provenance["data_cutoff_source"] == "CALLER_SUPPLIED"
    assert input_provenance["point_in_time_claim"] is False
    assert decision.company_id == company_id
    assert decision.period_id == PERIOD_ID
    assert decision.valuation_status == valuation.valuation_status
    assert decision.market_trend_state == "UPTREND"
    assert decision.relative_strength_state == "INSUFFICIENT_DATA"
    assert decision.relative_strength_industry == "INDUSTRY_OUTPERFORMING"
    assert decision.relative_strength_market == "MARKET_UNDERPERFORMING"
    assert decision.market_price_jalali_date == (1405, 2, 10)
    decision_observation = decision.metadata["valuation_market_price_observation"]
    assert decision_observation == observation
    assert decision_observation["source_jalali_date"] == (1405, 2, 10)
    assert decision_observation["as_of_jalali_date"] == AS_OF
    assert decision_observation["source"] == "CSV_PROVIDER"
    assert decision_observation["market_data_id"] == observation["market_data_id"]
    assert decision_observation["date_alert"] == observation["date_alert"]
    observation["source"] = "MUTATED_AFTER_HANDOFF"
    assert decision_observation["source"] == "CSV_PROVIDER"
    assert decision.evidence_summary["relative_strength_industry"] == "INDUSTRY_OUTPERFORMING"
    assert decision.evidence_summary["relative_strength_market"] == "MARKET_UNDERPERFORMING"
    assert decision.metadata["upstream_recalculation"] is False
    assert decision.metadata["market_score_used"] is False


def test_real_service_path_preserves_same_day_market_price_date(db):
    session, company_id = db
    session.add(_price_row(company_id, AS_OF, "1000.00"))
    session.flush()

    result = _run(session, company_id)

    assert result.valuation.market_price_jalali_date == AS_OF
    assert result.decision.market_price_jalali_date == AS_OF
    observation = result.decision.metadata["valuation_market_price_observation"]
    assert observation["as_of_jalali_date"] == AS_OF
    assert observation["source_jalali_date"] == AS_OF
    assert "date_alert" not in observation


def test_stage7_to_stage9_rejects_legacy_historical_pe_values(db):
    session, company_id = db
    session.add(_price_row(company_id, (1405, 2, 10), "1000.00"))
    session.flush()
    with pytest.raises(UnsupportedHistoricalPEInputError, match="historical_pe_values is unsupported"):
        _run(session, company_id, valuation_options={"historical_pe_values": [0.1, 9999.0]})

    baseline = _run(session, company_id, valuation_options={})
    with_industry = _run(
        session,
        company_id,
        valuation_options={
            "industry_forward_pe_values": [1.0, 5000.0],
            "industry_ttm_pe_values": [0.5, 7000.0],
        },
    )

    for field in (
        "valuation_status", "valuation_confidence", "valuation_risk_level",
        "expected_fair_value", "margin_of_safety_pct", "target_pe_source",
    ):
        assert getattr(with_industry.valuation, field) == getattr(baseline.valuation, field)
    for field in (
        "recommendation", "holding_status", "decision_confidence", "risk_level",
        "valuation_status", "expected_upside", "valuation_confidence",
    ):
        assert getattr(with_industry.decision, field) == getattr(baseline.decision, field)


def test_stage7_to_stage9_binds_envelope_before_decision_and_preserves_boundary(db, monkeypatch):
    session, company_id = db
    session.add(_price_row(company_id, (1405, 2, 10), "1000.00"))
    session.flush()
    invalid = _historical_envelope(company_id, financial_period_id=PERIOD_ID + 1)

    def stage9_must_not_run(*args, **kwargs):
        raise AssertionError("Stage 9 must not run for a rejected historical envelope")

    monkeypatch.setattr(DecisionEngine, "make_decision", stage9_must_not_run)
    with pytest.raises(HistoricalPEObservationContractError, match="financial_period_id"):
        _run(session, company_id, valuation_options={"historical_pe_observation_envelopes": [invalid]})

    monkeypatch.undo()
    envelope = _historical_envelope(company_id)
    valid = _run(
        session, company_id,
        valuation_options={"historical_pe_observation_envelopes": [envelope]},
    )
    provenance = valid.valuation.metadata["historical_pe_observation_provenance"]
    assert valid.decision.company_id == company_id
    assert valid.decision.period_id == PERIOD_ID
    assert provenance["status"] == "STRUCTURALLY_VALIDATED_REQUEST_BOUND_NOT_AUTHENTICATED"
    assert provenance["financial_period_id"] == PERIOD_ID
    assert provenance["analysis_cutoff"] == "2026-01-01T00:00:00+00:00"
    assert provenance["point_in_time_claim"] is False
    assert provenance["valuation_eligible"] is False
    assert valid.valuation.target_pe_source == "INSUFFICIENT_DATA"
    assert valid.valuation.historical_median_pe is None
    assert all(item.target_pe is None for item in valid.valuation.scenarios.values())

    with_industry = _run(
        session, company_id,
        valuation_options={
            "historical_pe_observation_envelopes": [_historical_envelope(company_id)],
            "industry_forward_pe_values": [1.0, 5000.0],
            "industry_ttm_pe_values": [0.5, 7000.0],
        },
    )
    assert with_industry.valuation.target_pe_source == valid.valuation.target_pe_source
    assert with_industry.valuation.historical_median_pe is None
    assert with_industry.valuation.metadata["historical_pe_observation_provenance"]["valuation_eligible"] is False
    for field in (
        "recommendation", "holding_status", "decision_confidence", "risk_level",
        "valuation_status", "expected_upside", "valuation_confidence",
    ):
        assert getattr(with_industry.decision, field) == getattr(valid.decision, field)


def test_real_service_path_does_not_leak_future_market_prices(db):
    session, company_id = db
    session.add_all([
        _price_row(company_id, (1405, 2, 10), "1000.00"),
        _price_row(company_id, (1405, 2, 12), "5000.00"),
        _price_row(company_id, (1406, 1, 1), "9000.00"),
    ])
    session.flush()

    result = _run(session, company_id)

    assert result.valuation.current_price == 1000.0
    assert result.valuation.metadata["market_price_observation"]["source_jalali_date"] == (1405, 2, 10)


def test_missing_price_fails_closed_before_stage9_runs(db, monkeypatch):
    session, company_id = db
    session.add(_price_row(company_id, (1405, 2, 20), "1000.00"))  # only a future row
    session.flush()

    def stage9_must_not_run(*args, **kwargs):
        raise AssertionError("Stage 9 must not run without an eligible Stage 7 price")

    monkeypatch.setattr(DecisionEngine, "make_decision", stage9_must_not_run)

    with pytest.raises(MarketPriceUnavailableError):
        _run(session, company_id)


def test_insufficient_market_evidence_is_not_presented_as_valid_market_analysis(db):
    session, company_id = db
    session.add(_price_row(company_id, (1405, 2, 10), "1000.00"))
    session.flush()

    valid = _run(session, company_id).decision
    insufficient = _run(
        session,
        company_id,
        market=_market(
            company_id,
            trend="INSUFFICIENT_DATA",
            momentum="INSUFFICIENT_DATA",
            liquidity="INSUFFICIENT_DATA",
            quality="INSUFFICIENT_DATA",
        ),
    ).decision

    assert insufficient.market_trend_state == "INSUFFICIENT_DATA"
    assert insufficient.market_momentum_state == "INSUFFICIENT_DATA"
    assert insufficient.liquidity_state == "INSUFFICIENT_DATA"
    assert insufficient.evidence_summary["market_trend"] == "INSUFFICIENT_DATA"
    assert insufficient.data_quality == "LIMITED"
    assert insufficient.decision_confidence < valid.decision_confidence
