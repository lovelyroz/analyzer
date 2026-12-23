"""Valuation Engine Module (Stage 7)."""

from src.valuation.schema import ScenarioValuation, ValuationResult
from src.valuation.parameters import (
    MODEL_VERSION,
    MIN_INDUSTRY_PEERS,
    SCENARIO_PE_MULTIPLIER,
    SCENARIO_WEIGHTS,
    ParameterIdentityError,
    ParameterMetadataAuditEvent,
    ParameterRecord,
    ParameterRegistry,
    ParameterSetVersion,
    ParameterVersionConflictError,
)
from src.valuation.models import (
    calculate_forward_pe,
    calculate_forward_pe_fair_value,
    calculate_nav_fair_value,
    calculate_margin_of_safety,
)
from src.valuation.engine import (
    HistoricalPEObservationContractError,
    UnsupportedHistoricalPEInputError,
    ValuationEngine,
)
from src.valuation.service import MarketPriceUnavailableError, calculate_valuation_as_of_jalali

__all__ = [
    "ScenarioValuation",
    "ValuationResult",
    "SCENARIO_WEIGHTS",
    "SCENARIO_PE_MULTIPLIER",
    "MIN_INDUSTRY_PEERS",
    "MODEL_VERSION",
    "ParameterIdentityError",
    "ParameterRecord",
    "ParameterSetVersion",
    "ParameterRegistry",
    "ParameterMetadataAuditEvent",
    "ParameterVersionConflictError",
    "calculate_forward_pe",
    "calculate_forward_pe_fair_value",
    "calculate_nav_fair_value",
    "calculate_margin_of_safety",
    "ValuationEngine",
    "UnsupportedHistoricalPEInputError",
    "HistoricalPEObservationContractError",
    "MarketPriceUnavailableError",
    "calculate_valuation_as_of_jalali",
]
