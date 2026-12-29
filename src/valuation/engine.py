import math
from collections.abc import Mapping
from copy import deepcopy
from datetime import datetime, timezone
from src.core.service_operation_logging import service_operation
from typing import Dict, List, Optional, Sequence

from src.forecast.schema import CompanyForecastResult, ForecastInputRef, normalize_datetime
from src.core.jalali import validate_jalali_date
from src.valuation.models import (
    calculate_forward_pe,
    calculate_forward_pe_fair_value,
    calculate_margin_of_safety,
)
from src.valuation.parameters import (
    LITERALS_OUTSIDE_REGISTRY,
    ConsumedParameters,
    ParameterRegistry,
    consume_parameter_set,
    select_parameter_set_for_valuation,
)
from src.valuation.schema import ScenarioValuation, ValuationResult


class UnsupportedHistoricalPEInputError(ValueError):
    """Raised when callers provide a precomputed historical P/E series."""


class HistoricalPEObservationContractError(ValueError):
    """Raised when a historical P/E provenance envelope is structurally invalid."""


_UNSUPPORTED_HISTORICAL_PE_MESSAGE = (
    "historical_pe_values is unsupported in Stage 7 V1: provide source-backed EPS "
    "and market observations with provenance; precomputed numeric P/E is not accepted."
)


def _finite_or_none(value: Optional[float]) -> Optional[float]:
    """Coerce non-finite floats (NaN/inf) to None so invalid inputs never leak NaN."""
    if value is None:
        return None
    try:
        numeric = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return numeric if math.isfinite(numeric) else None


def _clamp_score(value: Optional[float], default: float, params: ConsumedParameters) -> float:
    """Clamp a 0-100 score; None or non-finite input falls back to the default."""
    if value is None:
        return default
    try:
        numeric = float(value)
    except (TypeError, ValueError, OverflowError):
        return default
    if not math.isfinite(numeric):
        return default
    return max(params.score_bounds["minimum"], min(params.score_bounds["maximum"], numeric))


class ValuationEngine:
    """Stage 7 V1: Forward P/E valuation, benchmark hierarchy, scenarios and audit metadata."""

    @service_operation("valuation.engine.calculate_valuation")
    def calculate_valuation(
        self,
        company_id: int,
        period_id: int,
        industry_code: str,
        current_price: float,
        forecast_result: CompanyForecastResult,
        forecast_reliability_score: Optional[float] = None,
        nav_per_share: Optional[float] = None,
        *,
        valuation_date: Optional[datetime] = None,
        market_price_date: Optional[datetime] = None,
        data_cutoff_datetime: Optional[datetime] = None,
        historical_pe_values: Optional[Sequence[Optional[float]]] = None,
        historical_pe_observation_envelopes: Optional[Sequence[Mapping[str, object]]] = None,
        industry_forward_pe_values: Optional[Sequence[Optional[float]]] = None,
        industry_ttm_pe_values: Optional[Sequence[Optional[float]]] = None,
        probability_adjustments: Optional[Dict[str, float]] = None,
        probability_evidence: Optional[Dict[str, Dict[str, float]]] = None,
        probability_confidence: Optional[float] = None,
        data_quality_score: Optional[float] = None,
        scenario_pe_adjustments: Optional[Dict[str, float]] = None,
        scenario_pe_rationales: Optional[Dict[str, str]] = None,
        forecast_input_refs: Optional[Sequence[ForecastInputRef]] = None,
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
        parameter_version_key: Optional[str] = None,
    ) -> ValuationResult:
        if forecast_result.company_id != company_id:
            raise ValueError("forecast company_id does not match valuation company_id")
        if forecast_result.forecast_period_id != period_id:
            raise ValueError("forecast period_id does not match valuation period_id")

        # Preserve identity validation precedence, then reject this unsupported
        # legacy input before parameter selection or any valuation work.
        if historical_pe_values is not None and len(historical_pe_values) > 0:
            raise UnsupportedHistoricalPEInputError(_UNSUPPORTED_HISTORICAL_PE_MESSAGE)

        # D9: the effective data cutoff is determined BEFORE parameter selection
        # so that, when a dated selection is requested, it is the governing
        # timestamp. ``valuation_date`` is never used as a substitute.
        caller_cutoff = normalize_datetime(data_cutoff_datetime)
        if caller_cutoff is None:
            data_cutoff_datetime = forecast_result.data_cutoff_datetime
        else:
            data_cutoff_datetime = caller_cutoff
        data_cutoff_datetime = normalize_datetime(data_cutoff_datetime)
        historical_pe_provenance = self._validate_historical_pe_observation_envelopes(
            historical_pe_observation_envelopes,
            expected_company_id=company_id,
            expected_period_id=period_id,
            expected_analysis_cutoff=data_cutoff_datetime,
        )
        temporal_cutoff_source = (
            "CALLER_SUPPLIED" if caller_cutoff is not None else
            forecast_result.assumptions.get("data_cutoff_source") or
            ("FORECAST_RESULT_CUTOFF" if data_cutoff_datetime is not None else "NOT_PROVIDED")
        )
        if parameter_version_key is None:
            governing_as_of, as_of_source = self._resolve_parameter_governing_timestamp(
                parameter_registry, parameter_as_of, data_cutoff_datetime
            )
        else:
            if parameter_as_of is not None:
                raise ValueError(
                    "parameter_version_key cannot be combined with parameter_as_of; "
                    "explicit version selection does not perform PIT selection."
                )
            # Exact-key selection is explicit, but carries no temporal claim.
            governing_as_of, as_of_source = None, None

        # Parameters are selected and validated first, so an unavailable or
        # ambiguous set fails closed before any financial output is produced.
        selected_version, selection_meta = select_parameter_set_for_valuation(
            parameter_registry, governing_as_of, parameter_version_key
        )
        params = consume_parameter_set(selected_version)
        if probability_confidence is None:
            probability_confidence = params.score_defaults["probability_confidence"]
        if data_quality_score is None:
            data_quality_score = params.score_defaults["data_quality"]

        scenarios_input = {
            "bear": forecast_result.scenario_forecasts.bear,
            "base": forecast_result.scenario_forecasts.base,
            "bull": forecast_result.scenario_forecasts.bull,
        }

        # Industry arrays remain informational compatibility inputs. Historical
        # P/E is rejected above and is never normalized or recorded here.
        reported_forward_values = [
            _finite_or_none(value) for value in (industry_forward_pe_values or [])
        ]
        reported_ttm_values = [
            _finite_or_none(value) for value in (industry_ttm_pe_values or [])
        ]
        forward_values: List[Optional[float]] = []
        ttm_values: List[Optional[float]] = []
        valid_forward_count = 0

        historical_median = None
        industry_forward_median = None
        industry_ttm_median = None
        target_pe_base, target_source = self._select_target_pe(None)

        probability_confidence = _finite_or_none(probability_confidence)
        if probability_confidence is None:
            probability_confidence = params.score_defaults["probability_confidence"]
        valuation_date = normalize_datetime(valuation_date)
        market_price_date = normalize_datetime(market_price_date)
        # Stage 5's public ``input_refs`` assumption contains refs accepted by
        # its PIT guard. Its underscored ``__input_refs`` audit handle also
        # contains late refs that Stage 5 rejected and excluded from the
        # forecast; do not reclassify those dropped refs as inputs to valuation.
        # Validate accepted refs even if a caller supplied an empty override.
        embedded_refs = forecast_result.assumptions.get("input_refs")
        if embedded_refs is not None:
            normalized_embedded_refs = tuple(
                self._coerce_forecast_input_ref(ref)
                for ref in embedded_refs
            )
            forecast_input_refs = tuple(
                self._coerce_forecast_input_ref(ref)
                for ref in (forecast_input_refs or ())
            ) + normalized_embedded_refs
        else:
            forecast_input_refs = tuple(
                self._coerce_forecast_input_ref(ref)
                for ref in (forecast_input_refs or ())
            )
        self._reject_unverifiable_forecast_refs(
            forecast_input_refs=forecast_input_refs,
            data_cutoff_datetime=data_cutoff_datetime,
        )
        forecast_provenance = self._forecast_provenance_metadata(
            forecast_input_refs=forecast_input_refs,
            data_cutoff_datetime=data_cutoff_datetime,
            forecast_assumptions=forecast_result.assumptions,
            data_cutoff_source=temporal_cutoff_source,
        )
        probabilities, probability_meta = self._resolve_probabilities(
            probability_adjustments=probability_adjustments,
            probability_evidence=probability_evidence,
            params=params,
        )
        multiple_adjustments, multiple_meta = self._resolve_scenario_multiple_adjustments(
            scenario_pe_adjustments=scenario_pe_adjustments,
            scenario_pe_rationales=scenario_pe_rationales,
            params=params,
        )

        scenarios: Dict[str, ScenarioValuation] = {}
        flags: List[str] = []

        price = _finite_or_none(current_price)
        if price is not None and price <= 0:
            price = None
        for name, chain in scenarios_input.items():
            eps = _finite_or_none(chain.eps)
            scenario_flags = self._eps_flags(eps)
            target_pe = None if target_pe_base is None else target_pe_base * (1.0 + multiple_adjustments[name])
            forward_pe = calculate_forward_pe(eps, price)
            fair_value = calculate_forward_pe_fair_value(eps, target_pe)
            upside = calculate_margin_of_safety(fair_value, price)
            scenarios[name] = ScenarioValuation(
                scenario_name=name,
                target_pe=None if target_pe is None else round(target_pe, params.output_precision["pe"]),
                eps_forecast=eps,
                forward_pe=None if forward_pe is None else round(forward_pe, params.output_precision["pe"]),
                fair_value=fair_value,
                upside_downside_pct=upside,
                probability=probabilities[name],
                flags=scenario_flags,
            )
            flags.extend(scenario_flags)

        sign_flags = self._scenario_sign_change_flags(scenarios)
        for name, scenario_flags in sign_flags.items():
            scenarios[name].flags.extend(flag for flag in scenario_flags if flag not in scenarios[name].flags)
            flags.extend(scenario_flags)

        expected_fv = self._expected_fair_value(scenarios, params)
        expected_upside = calculate_margin_of_safety(expected_fv, price)
        base_upside = scenarios["base"].upside_downside_pct
        scenario_dispersion = self._scenario_dispersion(scenarios)

        if target_pe_base is None or expected_fv is None or base_upside is None:
            status = "INSUFFICIENT_DATA"
        else:
            status = self._valuation_status(expected_upside, base_upside, params)

        if self._scenario_order_warning(scenarios):
            flags.append("SCENARIO_ORDER_WARNING")

        reliability = _finite_or_none(forecast_reliability_score)
        if reliability is not None and reliability < params.alert_thresholds["low_forecast_reliability"]:
            flags.append("LOW_FORECAST_RELIABILITY")
        if scenario_dispersion is not None and scenario_dispersion > params.risk_thresholds["high_scenario_dispersion"]:
            flags.append("HIGH_SCENARIO_DISPERSION")

        confidence = self._valuation_confidence(
            forecast_reliability_score=reliability,
            probability_confidence=probability_confidence,
            data_quality_score=data_quality_score,
            benchmark_available=target_pe_base is not None,
            scenario_dispersion=scenario_dispersion,
            params=params,
        )
        risk = self._valuation_risk(scenarios, confidence, flags, scenario_dispersion, params)
        confidence_label = self._confidence_label(confidence, params)
        driver_ranking, driver_impact, driver_uncertainty, review_priority = self._driver_analysis(
            scenarios=scenarios,
            probability_confidence=probability_confidence,
            forecast_reliability=reliability,
            data_quality_score=data_quality_score,
            params=params,
        )
        alerts = self._alerts(
            scenarios=scenarios,
            target_source=target_source,
            reliability=reliability,
            dispersion=scenario_dispersion,
            historical_median=historical_median,
            driver_ranking=driver_ranking,
            params=params,
        )
        flags.extend(alerts)

        if any(flag in flags for flag in ("NEGATIVE_EPS", "ZERO_EPS", "SIGN_CHANGE")):
            if expected_fv is None:
                status = "NOT_APPLICABLE"

        dated_selection = bool(selection_meta.get("point_in_time_selection_applied"))
        cutoff_governed = dated_selection and as_of_source == "EFFECTIVE_DATA_CUTOFF"
        parameter_selection = {
            **selection_meta,
            # Overrides the generic caller-supplied label with what really governed.
            "as_of_source": as_of_source if dated_selection else None,
            "parameter_as_of_supplied": (
                None if parameter_as_of is None
                else normalize_datetime(parameter_as_of).isoformat()
            ),
            "historical_parameter_verification": (
                "DATED_VERSION_SELECTED" if dated_selection else
                "NOT_VERIFIED_EXPLICIT_VERSION" if selection_meta.get("mode") == "EXPLICIT_VERSION_KEY" else
                "UNVERIFIED_LEGACY_GENESIS"
            ),
            "version_key": params.version_key,
            "set_model_version": params.set_model_version,
            "effective_from": None if params.effective_from is None else normalize_datetime(params.effective_from).isoformat(),
            "effective_until": None if params.effective_until is None else normalize_datetime(params.effective_until).isoformat(),
            "material_fingerprint": params.material_fingerprint,
            "data_cutoff_datetime": None if data_cutoff_datetime is None else data_cutoff_datetime.isoformat(),
            "data_cutoff_source": temporal_cutoff_source,
            "data_cutoff_used_for_parameter_selection": cutoff_governed,
        }
        parameter_consumption = {
            "source": "SELECTED_PARAMETER_SET_ONLY",
            "consumed_names": list(params.consumed_names),
            "recorded_not_consumed_names": list(params.recorded_not_consumed_names),
            "hard_coded_literals_outside_registry": list(LITERALS_OUTSIDE_REGISTRY),
        }

        return ValuationResult(
            company_id=company_id,
            period_id=period_id,
            current_price=_finite_or_none(current_price),
            expected_fair_value=expected_fv,
            margin_of_safety_pct=expected_upside,
            valuation_status=status,
            valuation_confidence=round(confidence, params.output_precision["confidence"]),
            valuation_risk_level=risk,
            scenarios=scenarios,
            model_version=params.model_version,
            calculation_timestamp=datetime.now(timezone.utc),
            valuation_date=valuation_date,
            market_price_date=market_price_date,
            data_cutoff_datetime=data_cutoff_datetime or forecast_result.data_cutoff_datetime,
            target_pe_source=target_source,
            historical_median_pe=historical_median,
            industry_forward_pe_median=industry_forward_median,
            industry_ttm_pe_median=industry_ttm_median,
            industry_peer_count=valid_forward_count,
            forecast_reliability_score=reliability,
            probability_confidence=probability_confidence,
            valuation_confidence_label=confidence_label,
            valuation_risk_flags=sorted(set(flags)),
            alerts=alerts,
            valuation_driver_ranking=driver_ranking,
            driver_impact=driver_impact,
            driver_uncertainty=driver_uncertainty,
            review_priority=review_priority,
            valuation_data_quality=_clamp_score(data_quality_score, params.score_defaults["data_quality"], params),
            contract_version=params.contract_version,
            metadata={
                "industry_code": industry_code,
                "industry_benchmark_fields_are_legacy_informational": True,
                "expected_upside": expected_upside,
                "scenario_dispersion": scenario_dispersion,
                "scenario_dependency": {
                    "measure": "fair_value_dispersion",
                    "score": scenario_dispersion,
                    "separate_from_probability": True,
                },
                "legacy_industry_peer_minimum": params.min_industry_peers,
                "scenario_probability_sum": sum(probabilities.values()),
                "probability_adjustments_applied": {},
                "probability_evidence": probability_meta,
                "probability_evidence_families": list(params.probability_evidence_families),
                "scenario_multiple_policy": multiple_meta,
                "parameter_set_version": params.version_key,
                "parameter_snapshot": params.snapshot(),
                "parameter_selection": parameter_selection,
                "parameter_consumption": parameter_consumption,
                "nav_per_share_received": _finite_or_none(nav_per_share),
                "pit_inputs_required": True,
                "forecast_input_provenance": forecast_provenance,
                "benchmark_input_provenance": self._benchmark_input_provenance(
                    reported_forward_values,
                    reported_ttm_values,
                ),
                "historical_pe_observation_provenance": historical_pe_provenance,
            },
        )

    @staticmethod
    def _historical_pe_contract_error(path: str, detail: str) -> HistoricalPEObservationContractError:
        return HistoricalPEObservationContractError(
            f"{path} {detail}; structural contract violation rejected the envelope."
        )

    @classmethod
    def _validate_historical_pe_observation_envelopes(
        cls,
        envelopes: Optional[Sequence[Mapping[str, object]]],
        *,
        expected_company_id: int,
        expected_period_id: int,
        expected_analysis_cutoff: Optional[datetime],
    ) -> Dict[str, object]:
        contract = "HISTORICAL_PE_OBSERVATION_ENVELOPE_V1"
        request_cutoff = (
            None if expected_analysis_cutoff is None
            else cls._normalize_historical_pe_timestamp(
                expected_analysis_cutoff, "valuation request data_cutoff_datetime"
            )
        )
        if envelopes is None:
            return {
                "contract": contract, "status": "NO_OBSERVATION_ENVELOPES",
                "accepted_count": 0, "point_in_time_claim": False,
                "valuation_eligible": False, "company_id": expected_company_id,
                "financial_period_id": expected_period_id,
                "analysis_cutoff": None if request_cutoff is None else request_cutoff.isoformat(),
                "envelopes": [],
            }
        if isinstance(envelopes, (str, bytes, Mapping)) or not isinstance(envelopes, Sequence):
            raise cls._historical_pe_contract_error(
                "historical_pe_observation_envelopes", "must be a sequence of mappings"
            )
        if not envelopes:
            return {
                "contract": contract, "status": "NO_OBSERVATION_ENVELOPES",
                "accepted_count": 0, "point_in_time_claim": False,
                "valuation_eligible": False, "company_id": expected_company_id,
                "financial_period_id": expected_period_id,
                "analysis_cutoff": None if request_cutoff is None else request_cutoff.isoformat(),
                "envelopes": [],
            }

        if request_cutoff is None:
            raise cls._historical_pe_contract_error(
                "valuation request data_cutoff_datetime",
                "is required when observation envelopes are supplied",
            )

        required = (
            "kind", "company_id", "financial_period_id", "financial_period_ref",
            "financial_period_end_jalali", "market_observation_date_jalali",
            "eps_source_ref", "market_source_ref", "source_version_ref", "source_revision_ref",
            "eps_publication_at", "eps_available_at", "market_publication_at",
            "market_available_at", "analysis_cutoff",
        )
        normalized = []
        batch_company = None
        batch_cutoff = None
        identities = set()
        timestamp_fields = (
            "eps_publication_at", "eps_available_at", "market_publication_at", "market_available_at",
        )
        string_fields = (
            "financial_period_ref", "eps_source_ref", "market_source_ref",
            "source_version_ref", "source_revision_ref",
        )

        for index, raw in enumerate(envelopes):
            prefix = f"historical_pe_observation_envelopes[{index}]"
            if not isinstance(raw, Mapping):
                raise cls._historical_pe_contract_error(prefix, "must be a mapping")
            for field in required:
                if field not in raw:
                    raise cls._historical_pe_contract_error(f"{prefix}.{field}", "is required")
            kind = raw["kind"]
            if kind not in ("TTM", "FORWARD"):
                raise cls._historical_pe_contract_error(f"{prefix}.kind", "must be TTM or FORWARD")
            ids = {}
            for field in ("company_id", "financial_period_id"):
                value = raw[field]
                if type(value) is not int or value <= 0:
                    raise cls._historical_pe_contract_error(f"{prefix}.{field}", "must be a positive integer")
                ids[field] = value
            if ids["company_id"] != expected_company_id:
                raise cls._historical_pe_contract_error(
                    f"{prefix}.company_id", "must match the valuation company_id"
                )
            if ids["financial_period_id"] != expected_period_id:
                raise cls._historical_pe_contract_error(
                    f"{prefix}.financial_period_id", "must match the valuation period_id"
                )
            for field in string_fields:
                if not isinstance(raw[field], str) or not raw[field].strip():
                    raise cls._historical_pe_contract_error(f"{prefix}.{field}", "must be a non-empty string")

            dates = {}
            for field in ("financial_period_end_jalali", "market_observation_date_jalali"):
                value = raw[field]
                if isinstance(value, list):
                    value = tuple(value)
                try:
                    dates[field] = validate_jalali_date(value, label=f"{prefix}.{field}")
                except (TypeError, ValueError, OverflowError) as exc:
                    raise cls._historical_pe_contract_error(f"{prefix}.{field}", "must be a valid Jalali date") from exc

            cutoff = cls._normalize_historical_pe_timestamp(raw["analysis_cutoff"], f"{prefix}.analysis_cutoff")
            if cutoff != request_cutoff:
                raise cls._historical_pe_contract_error(
                    f"{prefix}.analysis_cutoff",
                    "must match the effective valuation request data_cutoff_datetime",
                )
            timestamps = {
                field: cls._normalize_historical_pe_timestamp(raw[field], f"{prefix}.{field}")
                for field in timestamp_fields
            }
            for publication, available in (
                ("eps_publication_at", "eps_available_at"),
                ("market_publication_at", "market_available_at"),
            ):
                if timestamps[publication] > timestamps[available]:
                    raise cls._historical_pe_contract_error(
                        f"{prefix}.{publication}", f"must not be after {available}"
                    )
            for field, value in timestamps.items():
                if value > cutoff:
                    raise cls._historical_pe_contract_error(
                        f"{prefix}.{field}", "must not be after analysis_cutoff"
                    )

            item = {
                "kind": kind, **ids, **dates,
                **{field: raw[field].strip() for field in string_fields},
                **{field: value.isoformat() for field, value in timestamps.items()},
                "analysis_cutoff": cutoff.isoformat(),
            }
            if kind == "FORWARD":
                for field in ("forecast_version_ref", "forecast_input_refs"):
                    if field not in raw:
                        raise cls._historical_pe_contract_error(f"{prefix}.{field}", "is required for FORWARD")
                version_ref = raw["forecast_version_ref"]
                if not isinstance(version_ref, str) or not version_ref.strip():
                    raise cls._historical_pe_contract_error(
                        f"{prefix}.forecast_version_ref", "must be a non-empty string"
                    )
                refs = raw["forecast_input_refs"]
                if isinstance(refs, (str, bytes, Mapping)) or not isinstance(refs, Sequence) or not refs:
                    raise cls._historical_pe_contract_error(
                        f"{prefix}.forecast_input_refs", "must be a non-empty sequence"
                    )
                coerced = []
                try:
                    for ref in refs:
                        coerced.append(cls._coerce_forecast_input_ref(ref))
                    cls._reject_unverifiable_forecast_refs(coerced, cutoff)
                except (TypeError, ValueError, OverflowError) as exc:
                    raise cls._historical_pe_contract_error(
                        f"{prefix}.forecast_input_refs", str(exc)
                    ) from exc
                item["forecast_version_ref"] = version_ref.strip()
                item["forecast_input_refs"] = [
                    {
                        "fact_key": ref.fact_key,
                        "report_version_id": ref.report_version_id,
                        "available_at": normalize_datetime(ref.available_at).isoformat(),
                        "source": deepcopy(ref.source),
                        "value_state": deepcopy(ref.value_state),
                        "value_origin": deepcopy(ref.value_origin),
                        "source_refs": tuple(deepcopy(ref.source_refs)),
                    }
                    for ref in coerced
                ]

            identity = (
                kind, ids["company_id"], ids["financial_period_id"],
                dates["market_observation_date_jalali"],
                raw["source_version_ref"].strip(), raw["source_revision_ref"].strip(),
            )
            if identity in identities:
                raise cls._historical_pe_contract_error(prefix, "duplicates an envelope identity")
            identities.add(identity)
            if batch_company is not None and ids["company_id"] != batch_company:
                raise cls._historical_pe_contract_error(prefix, "has mixed company_id in the batch")
            if batch_cutoff is not None and cutoff != batch_cutoff:
                raise cls._historical_pe_contract_error(prefix, "has mixed analysis_cutoff in the batch")
            batch_company, batch_cutoff = ids["company_id"], cutoff
            normalized.append(item)

        return {
            "contract": contract,
            "status": "STRUCTURALLY_VALIDATED_REQUEST_BOUND_NOT_AUTHENTICATED",
            "accepted_count": len(normalized),
            "point_in_time_claim": False,
            "valuation_eligible": False,
            "company_id": batch_company,
            "financial_period_id": expected_period_id,
            "analysis_cutoff": batch_cutoff.isoformat(),
            "envelopes": deepcopy(normalized),
        }

    @classmethod
    def _normalize_historical_pe_timestamp(cls, value: object, path: str) -> datetime:
        try:
            normalized = normalize_datetime(value)
        except (TypeError, ValueError, OverflowError, AttributeError) as exc:
            raise cls._historical_pe_contract_error(path, "must be a valid datetime or ISO-8601 value") from exc
        if normalized is None:
            raise cls._historical_pe_contract_error(path, "is required and must be a valid timestamp")
        return normalized

    @staticmethod
    def _benchmark_input_provenance(
        industry_forward_values: Sequence[Optional[float]],
        industry_ttm_values: Sequence[Optional[float]],
    ) -> Dict[str, object]:
        """Report the limits of legacy Industry numeric benchmark inputs.

        Numeric P/E values carry no company, period, source-version, or
        publication/availability linkage. These Industry arrays are disclosed for
        audit only and never contribute to authoritative valuation outputs.
        """
        series = {
            "industry_forward_pe": industry_forward_values,
            "industry_ttm_pe": industry_ttm_values,
        }
        return {
            "status": (
                "UNVERIFIABLE_NUMERIC_SERIES"
                if any(value is not None for values in series.values() for value in values)
                else "NO_VALID_NUMERIC_VALUES"
            ),
            "point_in_time_claim": False,
            "valuation_eligible": False,
            "identity_and_temporal_linkage": "NOT_VERIFIABLE_FROM_NUMERIC_VALUES",
            "series": {
                name: {
                    "valid_value_count": sum(value is not None for value in values),
                    "source_version_refs": "NOT_PROVIDED",
                    "company_identity": "NOT_VERIFIABLE",
                    "period_identity": "NOT_VERIFIABLE",
                    "observation_date": "NOT_PROVIDED",
                    "publication_availability": "NOT_PROVIDED",
                }
                for name, values in series.items()
            },
        }

    @staticmethod
    def _resolve_parameter_governing_timestamp(
        parameter_registry: Optional[ParameterRegistry],
        parameter_as_of: Optional[datetime],
        effective_cutoff: Optional[datetime],
    ) -> tuple[Optional[datetime], Optional[str]]:
        """Decide which instant governs dated parameter selection (D9).

        * Neither registry nor ``parameter_as_of`` supplied: legacy undated
          Genesis path; no timestamp is chosen and no historical validity is
          claimed.
        * A valid effective cutoff exists: it governs. An explicit
          ``parameter_as_of`` that differs from it is rejected, never silently
          honoured or overridden.
        * No cutoff exists but ``parameter_as_of`` was supplied: the caller's
          instant is used and labelled ``CALLER_SUPPLIED``.
        * Otherwise ``None`` is returned and the selector fails closed; no
          instant (including ``valuation_date``) is invented.
        """
        if parameter_registry is None and parameter_as_of is None:
            return None, None
        supplied = normalize_datetime(parameter_as_of)
        if effective_cutoff is not None:
            if supplied is not None and supplied != effective_cutoff:
                raise ValueError(
                    "Stage 7 parameter_as_of conflicts with the effective data "
                    f"cutoff (parameter_as_of={supplied.isoformat()}, "
                    f"data_cutoff_datetime={effective_cutoff.isoformat()}); "
                    "the data cutoff governs historical parameter selection, "
                    "so omit parameter_as_of or pass the same instant."
                )
            return effective_cutoff, "EFFECTIVE_DATA_CUTOFF"
        if supplied is not None:
            return supplied, "CALLER_SUPPLIED"
        return None, None

    @staticmethod
    def _valid_positive_count(values: Sequence[Optional[float]]) -> int:
        return sum(1 for value in values if value is not None and value == value and value > 0)

    @staticmethod
    def _coerce_forecast_input_ref(ref: object) -> ForecastInputRef:
        if isinstance(ref, ForecastInputRef):
            return ref
        if isinstance(ref, Mapping):
            try:
                return ForecastInputRef.from_mapping(dict(ref))
            except (KeyError, TypeError, ValueError, OverflowError) as exc:
                raise ValueError(
                    "forecast-input reference must contain a valid fact_key and available_at."
                ) from exc
        raise ValueError(
            "forecast-input references must be ForecastInputRef records or mappings."
        )

    @staticmethod
    def _reject_unverifiable_forecast_refs(
        forecast_input_refs: Optional[Sequence[ForecastInputRef]],
        data_cutoff_datetime: Optional[datetime],
    ) -> None:
        """Block future-known or undated forecast inputs on the valuation path.

        Mirrors the authoritative upstream availability predicate
        (``ForecastInputRef``: a forecast whose cutoff precedes ``available_at``
        is a point-in-time violation): a supplied reference dated after the
        effective cutoff carries information that was not knowable in time and
        is rejected; a supplied reference without any date cannot be verified
        and is likewise rejected instead of being silently treated as valid.
        ``None`` (no references supplied) preserves the historical boundary
        exactly. A ``None`` cutoff leaves dated references accepted — there is
        no bound to compare against and none is invented.
        """
        if not forecast_input_refs:
            return
        for ref in forecast_input_refs:
            fact_key = getattr(ref, "fact_key", None)
            if not isinstance(fact_key, str) or not fact_key.strip():
                raise ValueError("Stage 7 forecast-input provenance requires a non-empty fact_key.")
            try:
                available_at = normalize_datetime(getattr(ref, "available_at", None))
            except (TypeError, ValueError, OverflowError, AttributeError) as exc:
                raise ValueError(
                    "Stage 7 forecast-input provenance available_at must be a valid datetime or ISO-8601 value."
                ) from exc
            version = getattr(ref, "report_version_id", None)
            if version is not None and (
                isinstance(version, bool) or not isinstance(version, int) or version <= 0
            ):
                raise ValueError(
                    "Stage 7 forecast-input provenance report_version_id must be "
                    f"a positive integer or None (received {version!r})."
                )
            if available_at is None:
                raise ValueError(
                    "Stage 7 V1 cannot verify forecast-input provenance without "
                    f"available_at (report_version_id={version!r}); refusing to "
                    "treat undated provenance as valid."
                )
            if data_cutoff_datetime is not None and available_at > data_cutoff_datetime:
                raise ValueError(
                    "Stage 7 V1 rejects forecast inputs published after the "
                    f"valuation cutoff (report_version_id={version!r}, "
                    f"available_at={available_at.isoformat()}, "
                    f"data_cutoff_datetime={data_cutoff_datetime.isoformat()})."
                )

    @staticmethod
    def _forecast_provenance_metadata(
        forecast_input_refs: Optional[Sequence[ForecastInputRef]],
        data_cutoff_datetime: Optional[datetime],
        forecast_assumptions: Optional[Dict[str, object]] = None,
        data_cutoff_source: Optional[str] = None,
    ) -> Dict[str, object]:
        """Describe what Stage 7 actually verified without overstating PIT.

        A dated reference proves only that the declared reference is not later
        than the cutoff. It does not prove that every value consumed by Stage 5
        has a corresponding reference. Legacy forecasts without declarations
        remain calculable, but their provenance is explicitly unverifiable.
        """
        refs = tuple(forecast_input_refs or ())
        assumptions = forecast_assumptions or {}
        undeclared = list(assumptions.get("undeclared_mandatory_inputs") or ())
        dropped = list(assumptions.get("pit_dropped_values") or ())
        stage5_pit_valid = assumptions.get("pit_valid")
        cutoff_unverified = data_cutoff_source == "STAGE5_RUNTIME_FALLBACK_UNVERIFIED"

        if not refs and dropped:
            status = "PARTIAL_STAGE5_INPUTS_DROPPED_NO_ACCEPTED_REFS"
            temporal_status = (
                "STAGE5_DROPPED_INPUTS_UNVERIFIED_NO_CALLER_CUTOFF"
                if cutoff_unverified else "STAGE5_DROPPED_INPUTS_RECORDED"
            )
        elif not refs:
            status = "UNVERIFIABLE_NO_DECLARED_REFS"
            temporal_status = "NOT_VERIFIABLE"
        elif data_cutoff_datetime is None or cutoff_unverified:
            status = "UNVERIFIABLE_NO_CALLER_CUTOFF"
            temporal_status = "NOT_VERIFIABLE"
        else:
            temporal_status = "DECLARED_REFS_WITHIN_CUTOFF"
            status = (
                "DECLARED_REFS_VERIFIED_COVERAGE_UNPROVEN"
                if not undeclared and not dropped
                else "PARTIAL_DECLARED_PROVENANCE"
            )

        return {
            "contract": "STAGE7_FORECAST_INPUT_PROVENANCE_V1",
            "status": status,
            "temporal_status": temporal_status,
            "point_in_time_claim": False,
            "coverage_status": "NOT_PROVEN",
            "coverage_basis": "DECLARED_REFS_ONLY",
            "data_cutoff_datetime": (
                None if data_cutoff_datetime is None
                else data_cutoff_datetime.isoformat()
            ),
            "data_cutoff_source": data_cutoff_source or "NOT_PROVIDED",
            "accepted_ref_count": len(refs),
            "accepted_fact_keys": [ref.fact_key for ref in refs],
            "undeclared_mandatory_inputs": undeclared,
            "stage5_dropped_input_facts": dropped,
            "stage5_pit_valid": stage5_pit_valid,
        }

    @staticmethod
    def _select_target_pe(
        historical: Optional[float],
    ) -> tuple[Optional[float], str]:
        if historical is not None:
            return historical, "HISTORICAL_MEDIAN_PE"
        return None, "INSUFFICIENT_DATA"

    @staticmethod
    def _resolve_probabilities(
        probability_adjustments: Optional[Dict[str, float]],
        probability_evidence: Optional[Dict[str, Dict[str, float]]],
        params: ConsumedParameters,
    ) -> tuple[Dict[str, float], Dict[str, object]]:
        if probability_adjustments:
            raise ValueError("Direct probability_adjustments are not allowed in Stage 7 V1; use family-level probability_evidence")

        values = dict(params.scenario_weights)
        family_distributions: Dict[str, Dict[str, float]] = {}
        if probability_evidence:
            unknown = set(probability_evidence) - set(params.probability_evidence_families)
            if unknown:
                raise ValueError(f"Unknown probability evidence families: {sorted(unknown)}")
            for family, evidence in probability_evidence.items():
                if set(evidence) != set(values):
                    raise ValueError(f"Evidence family {family} must provide bear/base/bull scores")
                scores = {name: float(evidence[name]) for name in values}
                if any(not math.isfinite(score) or score < 0 or score > 1 for score in scores.values()):
                    raise ValueError(f"Evidence family {family} scores must be in [0, 1]")
                total = sum(scores.values())
                if total <= 0:
                    raise ValueError(f"Evidence family {family} must contain positive evidence")
                family_distributions[family] = {name: scores[name] / total for name in values}

            if family_distributions:
                family_mean = {
                    name: sum(dist[name] for dist in family_distributions.values()) / len(family_distributions)
                    for name in values
                }
                blend = max(0.0, min(1.0, params.probability_evidence_blend))
                for name in values:
                    values[name] = (1.0 - blend) * values[name] + blend * family_mean[name]

        values = {name: max(0.0, value) for name, value in values.items()}
        total = sum(values.values())
        if total <= 0:
            values = dict(params.scenario_weights)
            total = sum(values.values())
        resolved = {name: value / total for name, value in values.items()}
        return resolved, {
            "mode": "FAMILY_LEVEL_EQUAL_WEIGHT" if family_distributions else "PRIOR_ONLY",
            "families_used": list(family_distributions),
            "family_count": len(family_distributions),
            "correlated_metric_protection": "ONE_DISTRIBUTION_PER_FAMILY",
            "blend": params.probability_evidence_blend if family_distributions else 0.0,
            "family_distributions": family_distributions,
        }

    @staticmethod
    def _resolve_scenario_multiple_adjustments(
        scenario_pe_adjustments: Optional[Dict[str, float]],
        scenario_pe_rationales: Optional[Dict[str, str]],
        params: ConsumedParameters,
    ) -> tuple[Dict[str, float], Dict[str, object]]:
        adjustments = {name: 0.0 for name in params.scenario_weights}
        if scenario_pe_adjustments is None:
            return adjustments, {
                "mode": "NEUTRAL_BENCHMARK_MULTIPLE",
                "adjustments": adjustments,
                "rationales": {},
                "economic_justification_required": True,
                "versioned": True,
                "backtestable": True,
                "policy_version": params.scenario_multiple_policy_version,
            }

        unknown = set(scenario_pe_adjustments) - set(adjustments)
        if unknown:
            raise ValueError(f"Unknown scenario multiple names: {sorted(unknown)}")
        rationales = scenario_pe_rationales or {}
        for name, adjustment in scenario_pe_adjustments.items():
            value = float(adjustment)
            if not math.isfinite(value):
                raise ValueError(f"Scenario multiple adjustment for {name} must be finite")
            if abs(value) > params.scenario_multiple_max_abs_adjustment:
                raise ValueError(f"Scenario multiple adjustment for {name} exceeds V1 bound")
            if name != "base" and not str(rationales.get(name, "")).strip():
                raise ValueError(f"Economic rationale required for {name} scenario multiple adjustment")
            adjustments[name] = value
        if "base" in rationales and not str(rationales["base"]).strip():
            raise ValueError("Economic rationale for base scenario cannot be empty")
        return adjustments, {
            "mode": "EXPLICIT_ECONOMIC_SCENARIO_ADJUSTMENT",
            "adjustments": adjustments,
            "rationales": {name: str(value) for name, value in rationales.items() if name in adjustments},
            "economic_justification_required": True,
            "versioned": True,
            "backtestable": True,
            "max_abs_adjustment": params.scenario_multiple_max_abs_adjustment,
            "policy_version": params.scenario_multiple_policy_version,
        }

    @staticmethod
    def _eps_flags(eps: Optional[float]) -> List[str]:
        if eps is None:
            return ["NOT_APPLICABLE"]
        if eps < 0:
            return ["NEGATIVE_EPS", "NOT_APPLICABLE"]
        if eps == 0:
            return ["ZERO_EPS", "NOT_APPLICABLE"]
        return []

    @staticmethod
    def _scenario_sign_change_flags(scenarios: Dict[str, ScenarioValuation]) -> Dict[str, List[str]]:
        eps_values = {name: scenario.eps_forecast for name, scenario in scenarios.items()}
        if any(value is None for value in eps_values.values()):
            return {}
        signs = {name: value > 0 for name, value in eps_values.items()}
        if len(set(signs.values())) == 1:
            return {}
        result: Dict[str, List[str]] = {}
        for name, positive in signs.items():
            result[name] = ["SIGN_CHANGE", "PROFIT_TO_LOSS" if positive else "LOSS_TO_PROFIT"]
        return result

    @staticmethod
    def _scenario_order_warning(scenarios: Dict[str, ScenarioValuation]) -> bool:
        values = [scenarios[name].fair_value for name in ("bear", "base", "bull")]
        return all(value is not None for value in values) and not (values[0] <= values[1] <= values[2])

    @staticmethod
    def _expected_fair_value(scenarios: Dict[str, ScenarioValuation], params: ConsumedParameters) -> Optional[float]:
        valid = [s for s in scenarios.values() if s.fair_value is not None]
        if len(valid) != 3:
            return None
        return round(sum(s.fair_value * s.probability for s in valid), params.output_precision["fair_value"])

    @staticmethod
    def _scenario_dispersion(scenarios: Dict[str, ScenarioValuation]) -> Optional[float]:
        values = [s.fair_value for s in scenarios.values() if s.fair_value is not None]
        if len(values) != 3:
            return None
        base = scenarios["base"].fair_value
        if base is None or base <= 0:
            return None
        return (max(values) - min(values)) / base

    @staticmethod
    def _valuation_status(expected_upside: float, base_upside: float, params: ConsumedParameters) -> str:
        t = params.valuation_thresholds
        if expected_upside >= t["very_attractive_expected_upside"] and base_upside >= t["very_attractive_base_upside"]:
            return "VERY_ATTRACTIVE"
        if expected_upside >= t["attractive_expected_upside"] and base_upside >= t["attractive_base_upside"]:
            return "ATTRACTIVE"
        if expected_upside <= t["very_expensive_expected_upside"] and base_upside <= t["very_expensive_base_upside"]:
            return "VERY_EXPENSIVE"
        if expected_upside <= t["expensive_expected_upside"] and base_upside < t["expensive_base_upside"]:
            return "EXPENSIVE"
        return "FAIR"

    @staticmethod
    def _valuation_confidence(
        forecast_reliability_score: Optional[float],
        probability_confidence: float,
        data_quality_score: float,
        benchmark_available: bool,
        scenario_dispersion: Optional[float],
        params: ConsumedParameters,
    ) -> float:
        reliability = _clamp_score(forecast_reliability_score, params.score_defaults["reliability"], params)
        probability = _clamp_score(probability_confidence, params.score_defaults["probability_confidence"], params)
        quality = _clamp_score(data_quality_score, params.score_defaults["data_quality"], params)
        benchmark = params.benchmark_confidence_scores["available" if benchmark_available else "unavailable"]
        penalty = params.dispersion_penalty
        dispersion_penalty = 0.0 if scenario_dispersion is None else min(penalty["maximum"], scenario_dispersion * penalty["multiplier"])
        weights = params.confidence_component_weights
        return max(params.score_bounds["minimum"], min(params.score_bounds["maximum"], weights["reliability"] * reliability + weights["probability"] * probability + weights["quality"] * quality + weights["benchmark"] * benchmark - dispersion_penalty))

    @staticmethod
    def _confidence_label(score: float, params: ConsumedParameters) -> str:
        t = params.confidence_thresholds
        if score >= t["very_high"]:
            return "VERY_HIGH"
        if score >= t["high"]:
            return "HIGH"
        if score >= t["moderate"]:
            return "MODERATE"
        if score >= t["low"]:
            return "LOW"
        return "VERY_LOW"

    @staticmethod
    def _valuation_risk(
        scenarios: Dict[str, ScenarioValuation],
        confidence: float,
        flags: List[str],
        dispersion: Optional[float],
        params: ConsumedParameters,
    ) -> str:
        t = params.risk_thresholds
        if confidence < t["extreme_confidence"] or "NEGATIVE_EPS" in flags or "SIGN_CHANGE" in flags:
            return "EXTREME"
        bear = scenarios["bear"].upside_downside_pct
        if dispersion is not None and dispersion > t["high_scenario_dispersion"]:
            return "HIGH"
        if bear is not None and bear < t["high_bear_downside"]:
            return "HIGH"
        if confidence < t["medium_confidence"] or (bear is not None and bear < t["medium_bear_downside"]):
            return "MEDIUM"
        return "LOW"

    @staticmethod
    def _driver_analysis(
        scenarios: Dict[str, ScenarioValuation],
        probability_confidence: float,
        forecast_reliability: Optional[float],
        data_quality_score: float,
        params: ConsumedParameters,
    ) -> tuple[List[str], Dict[str, float], Dict[str, float], Dict[str, float]]:
        base = scenarios["base"]
        if base.fair_value is None or base.eps_forecast is None or base.target_pe is None:
            return [], {}, {}, {}
        p = params.sensitivity_perturbation
        # One-at-a-time sensitivity on the Stage 7 V1 valuation identity FV = EPS x target P/E.
        # EPS shock: hold the benchmark multiple fixed, recompute FV from perturbed EPS.
        eps_up = calculate_forward_pe_fair_value(base.eps_forecast * (1.0 + p), base.target_pe)
        eps_effect = abs(base.fair_value - eps_up) if eps_up is not None else None
        # Target-P/E shock: hold forecast EPS fixed, recompute FV from perturbed multiple.
        pe_up = calculate_forward_pe_fair_value(base.eps_forecast, base.target_pe * (1.0 + p))
        pe_effect = abs(base.fair_value - pe_up) if pe_up is not None else None
        if eps_effect is None or pe_effect is None:
            return [], {}, {}, {}
        drivers = {"EPS": eps_effect, "TARGET_PE": pe_effect}
        total = max(sum(drivers.values()), params.driver_normalization_floor)
        reliability = _clamp_score(forecast_reliability, params.score_defaults["reliability"], params)
        probability = _clamp_score(probability_confidence, params.score_defaults["probability_confidence"], params)
        quality = _clamp_score(data_quality_score, params.score_defaults["data_quality"], params)
        w = params.driver_uncertainty_weights
        lo, hi = params.score_bounds["minimum"], params.score_bounds["maximum"]
        uncertainty_base = max(lo, min(hi, (hi - reliability) * w["reliability"] + (hi - probability) * w["probability"] + (hi - quality) * w["quality"]))
        ranking = sorted(drivers, key=lambda key: (-drivers[key], key))
        precision = params.output_precision["driver"]
        impact_pct = {key: round(hi * value / total, precision) for key, value in drivers.items()}
        uncertainty = {key: round(uncertainty_base, precision) for key in drivers}
        review = {key: round(impact_pct[key] * uncertainty[key] / hi, precision) for key in drivers}
        return ranking, impact_pct, uncertainty, review

    @staticmethod
    def _alerts(
        scenarios: Dict[str, ScenarioValuation],
        target_source: str,
        reliability: Optional[float],
        dispersion: Optional[float],
        historical_median: Optional[float],
        driver_ranking: List[str],
        params: ConsumedParameters,
    ) -> List[str]:
        alert_thresholds = params.alert_thresholds
        alerts: List[str] = []
        if dispersion is not None and dispersion > alert_thresholds["high_scenario_dispersion"]:
            alerts.append("WARNING:HIGH_SCENARIO_DISPERSION")
        if reliability is not None and reliability < alert_thresholds["low_forecast_reliability"]:
            alerts.append("WARNING:LOW_FORECAST_RELIABILITY")
        if target_source == "INSUFFICIENT_DATA":
            alerts.append("CRITICAL:INSUFFICIENT_BENCHMARK_DATA")
        base = scenarios["base"]
        if base.target_pe is not None and base.forward_pe is not None and base.target_pe > 0:
            if base.forward_pe / base.target_pe >= alert_thresholds["benchmark_divergence_ratio"]:
                alerts.append("WATCH:VALUATION_ABOVE_TARGET_PE")
            elif base.target_pe / base.forward_pe >= alert_thresholds["benchmark_divergence_ratio"]:
                alerts.append("WATCH:VALUATION_BELOW_TARGET_PE")
        if historical_median is not None and base.forward_pe is not None and historical_median > 0:
            if base.forward_pe / historical_median >= alert_thresholds["historical_divergence_ratio"]:
                alerts.append("WATCH:FORWARD_PE_ABOVE_HISTORICAL")
            elif historical_median / base.forward_pe >= alert_thresholds["historical_divergence_ratio"]:
                alerts.append("WATCH:FORWARD_PE_BELOW_HISTORICAL")
        if driver_ranking:
            alerts.append(f"INFO:TOP_DRIVER:{driver_ranking[0]}")
        return sorted(set(alerts))
