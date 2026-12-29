"""Stage 5 runtime forecast production path (spec sections 9, 15-16, 25, 29).

The single entry point that turns Stage 1 facts plus a Stage 4 ``TrendResult``
into runtime forecast results:

    Stage 1 facts + Stage 4 TrendResult
        -> build_financial_context()
        -> ForecastEngine
        -> CompanyForecastResult

The queries read Stage 1, the adapter carries Stage 4 across, the builder
weights the share base, and the engine computes runtime scenarios. The service
returns those results and their input provenance in memory.

The caller owns the ``Session`` and therefore the transaction boundary, as in
``src/ingestion/service.py``; nothing here commits.

Stage 4 is authoritative for trend state, direction, seasonal and momentum
evidence, low base, sign change, data sufficiency and provenance. It enters
through ``build_financial_context`` exactly once and is never recalculated.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

import jdatetime
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.core.service_operation_logging import service_operation

from src.forecast.adapter import build_financial_context
from src.forecast.builder import build_weighted_average_shares
from src.forecast.engine import ForecastEngine
from src.forecast.queries import (
    FACT_SOURCE,
    load_financial_fact_periods,
    load_financial_facts,
    load_industry_code,
    load_share_history,
)
from src.forecast.schema import (
    CompanyForecastResult,
    ForecastInputRef,
    SUPPORTED_INDUSTRIES,
    normalize_datetime,
)
from src.trend.schema import TrendResult

# The seeded Stage 1 metric vocabulary (src/scripts/seed_data.py). Stage 5 reads
# codes rather than inventing its own fact names.
SHARE_HISTORY_POLICY_LEGACY_COMPAT = "LEGACY_COMPAT"
SHARE_HISTORY_POLICY_REQUIRE_CANONICAL = "REQUIRE_CANONICAL"
SUPPORTED_SHARE_HISTORY_POLICIES = frozenset({
    SHARE_HISTORY_POLICY_LEGACY_COMPAT,
    SHARE_HISTORY_POLICY_REQUIRE_CANONICAL,
})

DEFAULT_FACT_METRICS = (
    "REVENUE",
    "OPERATING_PROFIT",
    "NET_PROFIT",
    "TOTAL_EQUITY",
    "EPS",
)

# The Stage 5 EPS contract divides profit *attributable to common shareholders*
# (05_Stage5_Forecast_Engine.md section 9). Stage 1 exposes only NET_PROFIT —
# "سود (زیان) خالص" — with no NET_PROFIT_ATTRIBUTABLE metric and no documented
# equivalence between the two — so the production path cannot assert its facts
# are attributable and does not divide an unverified total. See
# ``_eps_attributable_basis``.
EPS_ATTRIBUTABLE_PROVENANCE_KEY = "eps_attributable_basis"


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)

def _validate_forecast_period(session: Session, company_id: int, forecast_period_id: int):
    """Require the output anchor period to belong to the forecast company."""
    from src.models.period import FinancialPeriod

    if type(company_id) is not int or company_id <= 0:
        raise ValueError("company_id must be a positive integer")
    if type(forecast_period_id) is not int or forecast_period_id <= 0:
        raise ValueError("forecast_period_id must be a positive integer")
    period = session.get(FinancialPeriod, forecast_period_id)
    if period is None or period.company_id != company_id:
        raise ValueError(
            f"forecast period {forecast_period_id} does not belong to company {company_id}"
        )
    return period


def _load_manual_share_base(
    session: Session,
    company_id: int,
    forecast_period_id: int,
    cutoff: datetime,
):
    """Use user-managed canonical observations when this company has any.

    Legacy ShareCountHistory remains the compatibility path for companies that
    have not started recording canonical observations. Once canonical history
    exists, incomplete coverage is returned as unavailable (never silently
    replaced by stale legacy counts).
    """
    from src.forecast.canonical_adapter import load_canonical_weighted_shares
    from src.models.canonical_share import CanonicalShareObservation
    from src.models.period import FinancialPeriod

    cutoff_utc_naive = normalize_datetime(cutoff).replace(tzinfo=None)
    has_manual_history = session.scalar(
        select(CanonicalShareObservation.share_observation_id)
        .where(
            CanonicalShareObservation.company_id == company_id,
            CanonicalShareObservation.recorded_at <= cutoff_utc_naive,
        )
        .limit(1)
    )
    if has_manual_history is None:
        return None

    period = session.get(FinancialPeriod, forecast_period_id)
    if period is None or period.company_id != company_id:
        raise ValueError(
            f"forecast period {forecast_period_id} does not belong to company {company_id}"
        )
    start = jdatetime.date.fromgregorian(date=period.start_date)
    end = jdatetime.date.fromgregorian(date=period.end_date)
    return load_canonical_weighted_shares(
        session, company_id,
        target_period_start_jalali=(start.year, start.month, start.day),
        target_period_end_jalali=(end.year, end.month, end.day),
        cutoff=normalize_datetime(cutoff),
    )


def _to_context(
    facts: Dict[str, float], *, canonical_mode: bool = False,
) -> Dict[str, Any]:
    """Rename Stage 1 metrics without confusing canonical actuals with forecasts.

    Legacy mode retains its established TOTAL_EQUITY mapping. In Canonical
    mode, TOTAL_EQUITY is a reported point-in-time stock, not a forecast
    closing-equity assumption, so it must not populate forecast_ending_equity.
    """
    names = {
        "REVENUE": "recent_run_rate_revenue",
        "OPERATING_PROFIT": "recent_operating_profit",
        "NET_PROFIT": "recent_net_profit",
        "TOTAL_EQUITY": "forecast_ending_equity",
    }
    return {
        names[code]: value
        for code, value in facts.items()
        if code in names and value is not None
        and not (canonical_mode and code == "TOTAL_EQUITY")
    }


def _ratio(numerator: Optional[float], denominator: Optional[float]
            ) -> Optional[float]:
    """A margin, or ``None`` when the division is not defined.

    A missing numerator or a missing / zero denominator is a missing ratio, not
    a zero one: a zero-revenue company has no margin to read off, and a missing
    input leaves nothing to divide.
    """
    if numerator is None or denominator is None or denominator == 0:
        return None
    return numerator / denominator


def _stage1_derived_context(
    periods: Sequence[Tuple[int, Any, Dict[str, float], List[ForecastInputRef]]],
    *,
    source: str = FACT_SOURCE,
) -> Tuple[Dict[str, Any], List[ForecastInputRef]]:
    """Derive the inputs the engine needs from the Stage 1 facts themselves.

    Gaps A, B, C and E all have the same shape: the engine expects a margin, an
    opening balance or a prior period, and the production path used to supply
    none of them, so the chain only ran because a caller injected them through
    ``extra_facts``. Every one of these is computable from facts already read
    under the same cutoff, so it is derived here rather than required.

    The latest period supplies the numerators and denominators. The nearest
    earlier valid observations supply opening equity and prior revenue, and they
    clear the same cutoff/publication rules because they come from the same
    PIT-restricted read.

    Nothing is fabricated: a ratio with no defined division, or an opening
    balance with no prior observation, stays absent and the engine records the
    absence rather than substituting the closing balance or a flat growth.
    """
    if not periods:
        return {}, []

    latest_facts = periods[-1][2]
    derived: Dict[str, Any] = {}
    refs: List[ForecastInputRef] = []

    revenue = latest_facts.get("REVENUE")
    operating_profit = latest_facts.get("OPERATING_PROFIT")
    net_profit = latest_facts.get("NET_PROFIT")

    # Operating margin moves on its own evidence (05_Stage5 section 7), so the
    # historical level the engine's margin hierarchy reads is the reported
    # operating profit over the reported revenue it was earned against.
    operating_margin = _ratio(operating_profit, revenue)
    if operating_margin is not None:
        derived["historical_operating_margin"] = operating_margin
        refs.append(ForecastInputRef(
            fact_key="DERIVED_OPERATING_MARGIN",
            report_version_id=None,
            available_at=_latest_publication(
                periods[-1][3], "REVENUE", "OPERATING_PROFIT"
            ),
            source="derived_from_" + source,
            source_refs=_derived_source_refs(periods[-1][3], "REVENUE", "OPERATING_PROFIT"),
        ))

    net_margin = _ratio(net_profit, revenue)
    if net_margin is not None:
        derived["historical_net_margin"] = net_margin
        refs.append(ForecastInputRef(
            fact_key="DERIVED_NET_MARGIN",
            report_version_id=None,
            available_at=_latest_publication(
                periods[-1][3], "REVENUE", "NET_PROFIT"
            ),
            source="derived_from_" + source,
            source_refs=_derived_source_refs(periods[-1][3], "REVENUE", "NET_PROFIT"),
        ))

    # Beginning equity must be the nearest earlier valid observation, not
    # merely the immediately preceding reporting period. A period may legitimately
    # omit equity while an older PIT-valid balance still establishes the opening
    # point for the latest reported ending equity.
    if len(periods) > 1:
        for _prior_id, _prior_end, prior_facts, prior_refs in reversed(periods[:-1]):
            prior_equity = prior_facts.get("TOTAL_EQUITY")
            if prior_equity is not None:
                derived["beginning_equity"] = prior_equity
                for ref in prior_refs:
                    if ref.fact_key == "TOTAL_EQUITY":
                        refs.append(ForecastInputRef(
                            fact_key="BEGINNING_EQUITY",
                            report_version_id=ref.report_version_id,
                            available_at=ref.available_at,
                            source=ref.source,
                            source_refs=(ref.source_refs or (_source_ref_identity(ref),)),
                        ))
                        break
                break

    # Historical revenue growth uses the nearest earlier actual observation.
    # Missing revenue in an intervening period must not force a fabricated
    # percentage or a false zero-base interpretation.
    if revenue is not None:
        for _prior_id, _prior_end, prior_facts, prior_refs in reversed(periods[:-1]):
            prior_revenue = prior_facts.get("REVENUE")
            if prior_revenue is not None:
                derived["prior_revenue"] = prior_revenue
                derived["current_revenue"] = revenue
                for ref in prior_refs:
                    if ref.fact_key == "REVENUE":
                        refs.append(ForecastInputRef(
                            fact_key="PRIOR_REVENUE",
                            report_version_id=ref.report_version_id,
                            available_at=ref.available_at,
                            source=ref.source,
                            source_refs=(ref.source_refs or (_source_ref_identity(ref),)),
                        ))
                        break
                break

    return derived, refs


def _source_ref_identity(ref: ForecastInputRef) -> str:
    namespace = ref.source or "unknown"
    version = "unknown" if ref.report_version_id is None else str(ref.report_version_id)
    return f"{namespace}:report_version:{version}:fact:{ref.fact_key}"


def _derived_source_refs(refs: Sequence[ForecastInputRef], *fact_keys: str) -> Tuple[str, ...]:
    return tuple(
        source_ref
        for ref in refs if ref.fact_key in fact_keys
        for source_ref in (ref.source_refs or (_source_ref_identity(ref),))
    )


def _stage1_dispersion_series(
    periods: Sequence[Tuple[int, Any, Dict[str, float], List[ForecastInputRef]]],
) -> Dict[str, Any]:
    """Historical observation series for Methodology v1 dispersion.

    Built from the same PIT-restricted period read as every other Stage 1
    derivation, so each element cleared the cutoff before it could enter a
    series. Revenue carries levels — the engine reads growth off consecutive
    pairs through its own zero-safe rule. Margins carry ``(profit, revenue)``
    pairs per period. A period missing a fact contributes a None placeholder
    rather than being dropped, so a gap breaks revenue adjacency instead of
    silently joining the periods around it.

    Each element is paired with its own period provenance under the matching
    ``*_refs`` key, so the engine's audit detail can name the eligible
    observation basis. There is no NII/NAV history in the Stage 1 read, so
    no financial series is built: the financial spread fails closed.
    """
    series: Dict[str, Any] = {}
    if not periods:
        return series
    revenue_levels: List[Any] = []
    revenue_refs: List[Any] = []
    operating_pairs: List[Any] = []
    operating_refs: List[Any] = []
    net_pairs: List[Any] = []
    net_refs: List[Any] = []
    for _period_id, _end_date, facts, period_refs in periods:
        by_key = {ref.fact_key: ref for ref in period_refs}
        revenue = facts.get("REVENUE")
        revenue_levels.append(revenue)
        revenue_refs.append(by_key.get("REVENUE"))
        operating = facts.get("OPERATING_PROFIT")
        operating_pairs.append((operating, revenue))
        operating_refs.append(
            [by_key.get("OPERATING_PROFIT"), by_key.get("REVENUE")])
        net = facts.get("NET_PROFIT")
        net_pairs.append((net, revenue))
        net_refs.append([by_key.get("NET_PROFIT"), by_key.get("REVENUE")])
    series["historical_revenue_series"] = revenue_levels
    series["historical_revenue_series_refs"] = revenue_refs
    series["historical_operating_series"] = operating_pairs
    series["historical_operating_series_refs"] = operating_refs
    series["historical_net_series"] = net_pairs
    series["historical_net_series_refs"] = net_refs
    return series


def _latest_publication(refs: Sequence[ForecastInputRef], *fact_keys: str
                        ) -> Optional[datetime]:
    """Latest publication time among the facts used to derive a value."""
    available = [
        ref.available_at
        for ref in refs
        if ref.fact_key in fact_keys and ref.available_at is not None
    ]
    return max(available) if available else None


def _eps_attributable_basis(extra_facts: Optional[Dict[str, Any]]) -> str:
    """Whether the net profit reaching EPS can be called attributable.

    The Stage 5 EPS contract divides profit attributable to common shareholders
    (05_Stage5_Forecast_Engine.md section 9). Stage 1 exposes NET_PROFIT —
    "سود (زیان) خالص", the bottom line of the consolidated statement — with no
    NET_PROFIT_ATTRIBUTABLE metric in its seeded vocabulary and no documented
    statement that the two are the same amount. Stage 1 also carries no minority
    interest fields, so the attributable portion cannot be isolated by
    subtraction either.

    So the data contract does not guarantee attributable profit, and the
    production path refuses to pretend it does: it does not divide an unverified
    total, does not invent a minority-interest amount to subtract, and does not
    treat NET_PROFIT and attributable profit as identical by default.

    A caller who has the attributable amount declares it, either as the amount
    itself or as an explicit equivalence for a reporting regime that publishes
    no minority interest. Both are the caller's own statement about its data,
    made through the override the API already exposes — never an assumption the
    engine makes on its own.
    """
    if not extra_facts:
        return "UNVERIFIED_TOTAL_NET_PROFIT"
    if extra_facts.get("net_profit_attributable") is not None:
        return "CALLER_DECLARED_NET_PROFIT_ATTRIBUTABLE"
    if extra_facts.get("net_profit_is_attributable") is True:
        return "CALLER_DECLARED_EQUIVALENCE"
    return "UNVERIFIED_TOTAL_NET_PROFIT"


@service_operation("forecast.service.generate_forecast")
def generate_forecast(
    session: Session,
    company_id: int,
    forecast_period_id: int,
    *,
    trend_result: Optional[TrendResult],
    data_cutoff_datetime: datetime,
    horizon: str = "12M",
    model_version: str = "V1.0",
    model_parameters: Optional[Dict[str, Any]] = None,
    extra_facts: Optional[Dict[str, Any]] = None,
    share_count: Optional[float] = None,
    calculation_timestamp: Optional[datetime] = None,
    canonical_metric_bindings: Optional[Mapping[str, Any]] = None,
    canonical_target_period_start_jalali: Optional[tuple[int, int, int]] = None,
    canonical_target_period_end_jalali: Optional[tuple[int, int, int]] = None,
    share_history_policy: str = SHARE_HISTORY_POLICY_LEGACY_COMPAT,
) -> CompanyForecastResult:
    """Run the Stage 5 production path for one company and forecast period.

    ``trend_result`` is the Stage 4 output for the same metric the caller is
    forecasting; pass ``None`` when Stage 4 has nothing to say and the engine
    will record the absence rather than invent evidence.

    ``extra_facts`` supplements Stage 1 with inputs the normalized layer cannot
    supply, and overrides them where both exist. It is the caller's declaration,
    not a second Stage 1 read. Margins, the opening equity and the prior revenue
    arc are derived from the Stage 1 facts themselves, so they are optional here
    rather than required; what cannot be derived from Stage 1 is the EPS
    attributable-profit basis, which the caller must state explicitly (see
    ``_eps_attributable_basis``).

    ``share_count`` is the caller's escape hatch for a share base that cannot be
    derived from ``ShareCountHistory``; it never supplants the weighted average
    the builder produced.

    ``calculation_timestamp`` dates this runtime result. When omitted, the
    current UTC instant is used. The service reads source inputs through the
    caller-owned Session and returns the result without persisting it.

    Canonical financial mode is opted into with ``canonical_metric_bindings``
    and needs an explicit Jalali share-window start and end. In the default
    financial mode, user-managed canonical share observations are preferred
    when visible at the data cutoff and are weighted over the selected
    FinancialPeriod; companies without visible canonical observations retain
    the legacy ShareCountHistory/CorporateAction reader by default. Callers
    requiring a verifiable share-count availability timestamp can set
    ``share_history_policy="REQUIRE_CANONICAL"``; when no canonical
    observation is visible, the share denominator stays unavailable and the
    result records the reason instead of reading legacy history.

    Returns the runtime engine result. Its scenario records and input
    provenance remain available in memory through ``records()``.
    """
    if share_history_policy not in SUPPORTED_SHARE_HISTORY_POLICIES:
        raise ValueError(
            "share_history_policy must be one of: "
            + ", ".join(sorted(SUPPORTED_SHARE_HISTORY_POLICIES))
        )

    share_history_audit = None
    industry_code = load_industry_code(session, company_id)
    if industry_code is None:
        raise ValueError(f"no Stage 1 company found for company_id={company_id}")
    if industry_code not in SUPPORTED_INDUSTRIES:
        raise ValueError(
            f"unsupported Stage 5 industry for company_id={company_id}: "
            f"{industry_code!r}"
        )

    # The forecast result persists a legacy FinancialPeriod FK as its output
    # identity in both read modes. Validate that anchor before either branch.
    _validate_forecast_period(session, company_id, forecast_period_id)

    if canonical_metric_bindings is None:
        facts, input_refs = load_financial_facts(
            session, company_id,
            cutoff=data_cutoff_datetime,
            metric_codes=DEFAULT_FACT_METRICS,
        )
        periods = load_financial_fact_periods(
            session, company_id,
            cutoff=data_cutoff_datetime,
            metric_codes=DEFAULT_FACT_METRICS,
        )
        canonical_mode = False
        canonical_share_result = _load_manual_share_base(
            session, company_id, forecast_period_id, data_cutoff_datetime,
        )
        canonical_share_refs = (
            list(canonical_share_result.input_refs)
            if canonical_share_result is not None else []
        )
    else:
        # Supplying the mapping is the explicit opt-in. Invalid/empty canonical
        # input raises a stable error; this branch never falls back to legacy
        # financial facts or caller-provided alternate financial values.
        if extra_facts or share_count is not None:
            from src.forecast.canonical_adapter import CanonicalReadError
            raise CanonicalReadError("CANONICAL_LEGACY_FACT_OVERRIDE_FORBIDDEN")
        from src.forecast.canonical_adapter import (
            load_canonical_weighted_shares, load_stage5_input,
        )
        canonical_input = load_stage5_input(
            session, company_id, cutoff=data_cutoff_datetime,
            bindings=canonical_metric_bindings,
        )
        facts = dict(canonical_input.facts)
        input_refs = list(canonical_input.input_refs)
        periods = list(canonical_input.periods)
        canonical_mode = True
        canonical_share_result = load_canonical_weighted_shares(
            session, company_id,
            target_period_start_jalali=canonical_target_period_start_jalali,
            target_period_end_jalali=canonical_target_period_end_jalali,
            cutoff=normalize_datetime(data_cutoff_datetime),
        )
        weighted_shares = canonical_share_result.shares
        canonical_share_refs = list(canonical_share_result.input_refs)

    derived, derived_refs = _stage1_derived_context(
        periods,
        source="canonical_financial_facts" if canonical_mode else FACT_SOURCE,
    )
    dispersion = _stage1_dispersion_series(periods)
    # Stable provenance order: source-period refs, derived Stage 1 refs, then
    # canonical share-history refs. Keep all financial provenance and give the
    # canonical share contribution an explicit final position.
    input_refs = [*input_refs, *derived_refs, *canonical_share_refs]
    if not canonical_mode:
        if canonical_share_result is not None:
            weighted_shares = canonical_share_result.shares
        elif share_history_policy == SHARE_HISTORY_POLICY_REQUIRE_CANONICAL:
            # The legacy table has no publication/recorded timestamp, so its
            # effective_date cannot establish Point-in-Time availability.
            # Strict callers retain the rest of the forecast but receive no
            # share denominator and therefore no EPS derived from it.
            weighted_shares = None
            share_history_audit = {
                "status": "UNAVAILABLE",
                "reason": "CANONICAL_SHARE_HISTORY_REQUIRED",
                "policy": SHARE_HISTORY_POLICY_REQUIRE_CANONICAL,
            }
        else:
            history, actions = load_share_history(
                session, company_id, cutoff=data_cutoff_datetime,
            )
            weighted_shares = build_weighted_average_shares(
                history, actions, cutoff=data_cutoff_datetime,
            )

    financial_context: Dict[str, Any] = {}
    # Preserve the explicit read-mode boundary for the engine. Canonical BANK
    # inputs are not yet a complete specialized Stage 5 contract.
    financial_context["__canonical_mode"] = canonical_mode
    financial_context.update(_to_context(facts, canonical_mode=canonical_mode))
    if canonical_mode and facts.get("REVENUE") is None:
        # Stage 4 may offer a recent run-rate derived outside this canonical
        # read. Preserve the canonical missing value instead of filling it.
        financial_context["recent_run_rate_revenue"] = None
    # The Stage 1 derivations are the baseline. ``extra_facts`` is applied after
    # them, so a caller's explicit declaration still wins and the derivation
    # only ever fills a gap Stage 1 can itself close.
    financial_context.update(derived)
    # Methodology v1 dispersion reads the Stage 1 series by default; a caller
    # series declared through ``extra_facts`` still wins, like every override.
    financial_context.update(dispersion)
    if extra_facts:
        financial_context.update(extra_facts)
    if model_parameters:
        financial_context["model_parameters"] = model_parameters
    if share_count is not None:
        financial_context["share_count"] = share_count
    financial_context["forecast_weighted_average_shares"] = weighted_shares
    financial_context["calculation_timestamp"] = calculation_timestamp or _utc_now()
    financial_context[EPS_ATTRIBUTABLE_PROVENANCE_KEY] = \
        _eps_attributable_basis(extra_facts)

    financial_context = build_financial_context(
        trend_result,
        financial_context,
        input_refs=input_refs or None,
    )

    forecast = ForecastEngine().generate_forecast(
        company_id,
        forecast_period_id,
        industry_code,
        financial_context,
        trend_state=(
            trend_result.trend_state if trend_result is not None else None
        ),
        data_cutoff_datetime=data_cutoff_datetime,
        horizon=horizon,
        model_version=model_version,
    )

    if canonical_share_result is not None:
        share_history_audit = canonical_share_result.audit_detail()
    if share_history_audit is not None:
        forecast.assumptions["canonical_share_history"] = share_history_audit
        for chain in (
            forecast.scenario_forecasts.bear,
            forecast.scenario_forecasts.base,
            forecast.scenario_forecasts.bull,
        ):
            chain.assumptions["canonical_share_history"] = share_history_audit

    return forecast
