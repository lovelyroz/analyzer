import copy
import hashlib
import json
import math
from collections.abc import Mapping as _AbcMapping
from dataclasses import dataclass, replace
from datetime import date, datetime
from decimal import Decimal
from types import MappingProxyType
from typing import Dict, Mapping, Optional, Tuple

from src.forecast.schema import normalize_datetime

# Backward-compatible export retained for existing package consumers.
# Stage 7 V1 no longer uses hard-coded industry target P/E values; target multiples
# come from the benchmark hierarchy and explicit, evidence-backed scenario inputs.
INDUSTRY_TARGET_PE: Dict[str, float] = {}

SCENARIO_WEIGHTS: Dict[str, float] = {
    "bear": 0.20,
    "base": 0.60,
    "bull": 0.20,
}

# Backward-compatible neutral export. V1 intentionally does not use arbitrary
# 0.9/1.0/1.1 scenario gaps; absent explicit economic evidence, all scenarios
# use the benchmark multiple unchanged.
SCENARIO_PE_MULTIPLIER: Dict[str, float] = {
    "bear": 1.00,
    "base": 1.00,
    "bull": 1.00,
}

# Scenario probabilities are built from four family-level evidence distributions.
# Each family receives one vote; correlated metrics must be aggregated before this
# contract. The blend is versioned and backtestable rather than an architecture constant.
PROBABILITY_EVIDENCE_FAMILIES: Tuple[str, ...] = (
    "FUNDAMENTAL_DIRECTION",
    "FORECAST_DIRECTION",
    "PROFITABILITY_ASSUMPTION_RISK",
    "DATA_STRUCTURAL_RISK",
)
PROBABILITY_EVIDENCE_BLEND = 0.25

# V1 does not impose an arbitrary Bear/Base/Bull P/E gap. With no explicit
# economic evidence, all scenarios use the same benchmark multiple. Scenario-
# specific multiple changes must be supplied with an economic rationale and are
# bounded so the mechanism remains explainable, versioned and backtestable.
SCENARIO_MULTIPLE_MAX_ABS_ADJUSTMENT = 0.20
SCENARIO_MULTIPLE_POLICY_VERSION = "STAGE7_V1_EVIDENCE_BACKED"

VALUATION_THRESHOLDS: Dict[str, float] = {
    "very_attractive_expected_upside": 30.0,
    "very_attractive_base_upside": 15.0,
    "attractive_expected_upside": 15.0,
    "attractive_base_upside": 5.0,
    "expensive_expected_upside": -10.0,
    "expensive_base_upside": 0.0,
    "very_expensive_expected_upside": -25.0,
    "very_expensive_base_upside": -10.0,
}

CONFIDENCE_THRESHOLDS: Dict[str, float] = {
    "very_high": 90.0,
    "high": 75.0,
    "moderate": 60.0,
    "low": 40.0,
}

RISK_THRESHOLDS: Dict[str, float] = {
    "extreme_confidence": 40.0,
    "high_scenario_dispersion": 0.50,
    "high_bear_downside": -30.0,
    "medium_confidence": 60.0,
    "medium_bear_downside": -15.0,
}

ALERT_THRESHOLDS: Dict[str, float] = {
    "high_scenario_dispersion": 0.50,
    "low_forecast_reliability": 40.0,
    "benchmark_divergence_ratio": 1.50,
    "historical_divergence_ratio": 1.50,
    "industry_divergence_ratio": 1.50,
    "high_dependence_share": 0.60,
}

# One-at-a-time sensitivity shock for V1 driver impact calculations.
SENSITIVITY_PERTURBATION = 0.10

MIN_INDUSTRY_PEERS = 8
MODEL_VERSION = "STAGE7_V1"
CONTRACT_VERSION = "VALUATION_CONTRACT_V1"

# Output-affecting engine policy values, versioned with the rest of Stage 7.
SCORE_DEFAULTS = {"reliability": 50.0, "probability_confidence": 50.0, "data_quality": 100.0}
SCORE_BOUNDS = {"minimum": 0.0, "maximum": 100.0}
CONFIDENCE_COMPONENT_WEIGHTS = {"reliability": 0.40, "probability": 0.20, "quality": 0.20, "benchmark": 0.20}
BENCHMARK_CONFIDENCE_SCORES = {"available": 100.0, "unavailable": 25.0}
DISPERSION_PENALTY = {"multiplier": 50.0, "maximum": 40.0}
DRIVER_UNCERTAINTY_WEIGHTS = {"reliability": 0.5, "probability": 0.3, "quality": 0.2}
DRIVER_NORMALIZATION_FLOOR = 1e-9
OUTPUT_PRECISION = {"pe": 4, "driver": 4, "confidence": 4, "fair_value": 2}


# ---------------------------------------------------------------------------
# P33 — Effective-dated parameter versioning (mechanism only; no policy)
# ---------------------------------------------------------------------------
"""Auditable parameter-version records for Stage 7 V1.

Provided today (verified facts only, no owner decision needed):

* A genesis snapshot built PROGRAMMATICALLY from the live module constants
  above, so recorded values cannot drift from executed values.
* Exact-key resolution (``resolve_parameter_set``): deterministic, with
  explicit errors for missing keys — never a silent fallback to current.
* Date-based selection (``resolve_parameter_set_as_of``) with honest
  semantics: only explicitly dated versions participate; the undated genesis
  record NEVER stands in for history; future-effective versions are never
  selected; overlaps raise instead of picking silently.

Deliberately NOT provided (needs R8/R7 owner decisions):

* ``effective_from`` dates for the existing constants (unknowable from any
  evidence — inventing them is forbidden, so genesis records carry ``None``
  with that meaning recorded explicitly);
* a database-backed registry (no architectural evidence supports one);
* any change to financial values, formulas, or thresholds (every record
  mirrors a live constant; descriptions describe, they do not decide).
"""

GENESIS_VERSION_KEY = "STAGE7_V1/GENESIS"

_UNVERSIONED_GENESIS_NOTE = (
    "Genesis record: temporal validity unknown; never valid "
    "for historical date selection (R8 pending)."
)


# ---------------------------------------------------------------------------
# T4-2 — Deep immutability primitives (read behaviour preserved)
# ---------------------------------------------------------------------------
class FrozenDict(_AbcMapping):
    """Read-only mapping; every nested value is recursively frozen.

    Reads behave like a ``dict`` (indexing, iteration, ``len``, ``items`` and
    equality with plain mappings). Any write raises ``TypeError``/``AttributeError``.
    """

    __slots__ = ("_data",)

    def __init__(self, data=()):
        object.__setattr__(
            self,
            "_data",
            MappingProxyType(
                {key: freeze_parameter_value(item) for key, item in dict(data).items()}
            ),
        )

    def __getitem__(self, key):
        return self._data[key]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)

    def __repr__(self):
        return f"FrozenDict({self._data!r})"

    def __setattr__(self, name, value):
        raise AttributeError("FrozenDict is immutable.")

    def __delattr__(self, name):
        raise AttributeError("FrozenDict is immutable.")

    def __reduce__(self):
        # Supports copy.copy / copy.deepcopy / pickle; the constructor re-freezes.
        return (FrozenDict, (dict(self._data),))

    __hash__ = None


class FrozenList(tuple):
    """Immutable stand-in for a ``list`` value (marker type so snapshots restore a ``list``).

    Compares equal to a ``list`` with the same items, so existing read/compare
    behaviour is preserved.
    """

    __slots__ = ()

    def __new__(cls, items=()):
        return super().__new__(cls, tuple(freeze_parameter_value(item) for item in items))

    def __eq__(self, other):
        if isinstance(other, list):
            return tuple.__eq__(self, tuple(other))
        return tuple.__eq__(self, other)

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    __hash__ = tuple.__hash__

    def __repr__(self):
        return f"FrozenList({list(self)!r})"


class FrozenSet(frozenset):
    """Immutable stand-in for a ``set`` value (marker type so snapshots restore a ``set``)."""

    __slots__ = ()

    def __new__(cls, items=()):
        return super().__new__(cls, (freeze_parameter_value(item) for item in items))


def freeze_parameter_value(value: object) -> object:
    """Return an independent, recursively immutable copy of ``value``.

    dict/Mapping -> ``FrozenDict``; list -> ``FrozenList``; set -> ``FrozenSet``;
    tuple/frozenset keep their type with frozen members. Scalars and any other
    type are deep-copied (opaque custom objects cannot be proxied; parameter
    values are expected to be scalars, strings and these containers).
    """
    if isinstance(value, _AbcMapping):
        return FrozenDict(value)
    if isinstance(value, (list, FrozenList)):
        return FrozenList(value)
    if isinstance(value, (set, FrozenSet)):
        return FrozenSet(value)
    if type(value) is tuple:
        return tuple(freeze_parameter_value(item) for item in value)
    if type(value) is frozenset:
        return frozenset(freeze_parameter_value(item) for item in value)
    return copy.deepcopy(value)


def thaw_parameter_value(value: object) -> object:
    """Return a fresh, plain mutable copy (dict/list/set) of a frozen value.

    Used for audit snapshots so serialized output keeps its original shape.
    """
    if isinstance(value, _AbcMapping):
        return {key: thaw_parameter_value(item) for key, item in value.items()}
    if isinstance(value, FrozenList):
        return [thaw_parameter_value(item) for item in value]
    if isinstance(value, FrozenSet):
        return {thaw_parameter_value(item) for item in value}
    if type(value) is tuple:
        return tuple(thaw_parameter_value(item) for item in value)
    if type(value) is frozenset:
        return frozenset(thaw_parameter_value(item) for item in value)
    return copy.deepcopy(value)


def _validate_effective_from(value: Optional[datetime]) -> None:
    """Enforce the declared runtime type for effective-dated records.

    Date normalization and UTC comparison remain centralized in
    ``normalize_datetime``. Accepting arbitrary values here would defer a bad
    registry entry until selection and could fail with an unrelated attribute
    error instead of a clear contract error.
    """
    if value is not None and not isinstance(value, datetime):
        raise TypeError("effective_from must be a datetime or None.")


class ParameterRegistryInvalidError(ValueError):
    """A ``ParameterRegistry`` was constructed with an invalid version collection."""


class ParameterEffectiveDateEvidenceError(LookupError):
    """A dated version cannot be selected without an approved evidence contract."""


class ParameterIdentityError(ValueError):
    """A parameter definition contains a value with no deterministic identity."""


class ParameterVersionConflictError(ValueError):
    """An existing immutable version key was re-used for different content."""


def _canonical_identity_value(value: object) -> object:
    """Convert supported parameter metadata to a type-preserving JSON value.

    Unknown objects fail closed. ``deepcopy`` protects snapshots from caller
    aliases, but it cannot establish a stable semantic identity for arbitrary
    user-defined objects.
    """
    if value is None:
        return {"type": "none"}
    if isinstance(value, bool):
        return {"type": "bool", "value": value}
    if isinstance(value, int):
        return {"type": "int", "value": str(value)}
    if isinstance(value, float):
        # Identity must be available even for an invalid numeric payload so
        # the immutable version can be constructed and the established
        # consumer validation can raise ParameterSetInvalidError at use time.
        # float.hex() has deterministic spellings for NaN and infinities;
        # this does not make those values valid for valuation.
        return {"type": "float", "value": value.hex()}
    if isinstance(value, Decimal):
        # As with floats, this is an identity encoding only. Consumption still
        # applies the stricter numeric type and finiteness checks.
        parts = value.as_tuple()
        return {"type": "decimal", "sign": parts.sign, "digits": list(parts.digits), "exponent": parts.exponent}
    if isinstance(value, datetime):
        return {"type": "datetime", "value": normalize_datetime(value).isoformat()}
    if isinstance(value, date):
        return {"type": "date", "value": value.isoformat()}
    if isinstance(value, str):
        return {"type": "str", "value": value}
    if isinstance(value, bytes):
        return {"type": "bytes", "value": value.hex()}
    if isinstance(value, _AbcMapping):
        items = []
        for key, item in value.items():
            if not isinstance(key, str):
                raise ParameterIdentityError("Parameter mapping keys must be strings for canonical identity.")
            items.append((key, _canonical_identity_value(item)))
        return {"type": "mapping", "items": sorted(items, key=lambda pair: pair[0])}
    if isinstance(value, (FrozenList, list)):
        return {"type": "list", "items": [_canonical_identity_value(item) for item in value]}
    if isinstance(value, tuple):
        return {"type": "tuple", "items": [_canonical_identity_value(item) for item in value]}
    if isinstance(value, (FrozenSet, set, frozenset)):
        items = [_canonical_identity_value(item) for item in value]
        items.sort(key=lambda item: json.dumps(item, sort_keys=True, separators=(",", ":")))
        return {"type": "set", "items": items}
    raise ParameterIdentityError(
        f"Unsupported parameter identity type: {type(value).__module__}.{type(value).__qualname__}."
    )


def _canonical_json(value: object) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _identity_datetime(value: Optional[datetime]) -> object:
    return _canonical_identity_value(value)


@dataclass(frozen=True)
class ParameterRecord:
    parameter_name: str
    parameter_value: object
    effective_from: Optional[datetime]
    description: str
    unit: Optional[str] = None
    formula: Optional[str] = None
    bounds: object = None
    constraints: object = None
    source: Optional[str] = None
    extraction_method: Optional[str] = None
    effective_until: Optional[datetime] = None
    semantic_context: object = None

    def __post_init__(self) -> None:
        _validate_effective_from(self.effective_from)
        _validate_effective_from(self.effective_until)
        if not isinstance(self.parameter_name, str) or not self.parameter_name.strip():
            raise ValueError("parameter_name must be a non-empty string.")
        if not isinstance(self.description, str):
            raise TypeError("description must be a string.")
        for field_name in ("unit", "formula", "source", "extraction_method"):
            field_value = getattr(self, field_name)
            if field_value is not None and (not isinstance(field_value, str) or not field_value.strip()):
                raise TypeError(f"{field_name} must be a non-empty string or None.")
        # T4-2: ``frozen=True`` only protects the attribute binding; freeze the
        # value itself recursively and detach it from the caller's object.
        object.__setattr__(self, "parameter_value", freeze_parameter_value(self.parameter_value))
        for field_name in ("bounds", "constraints", "semantic_context"):
            object.__setattr__(self, field_name, freeze_parameter_value(getattr(self, field_name)))
        if self.effective_from is not None and self.effective_until is not None:
            if normalize_datetime(self.effective_until) <= normalize_datetime(self.effective_from):
                raise ValueError("parameter effective_until must be later than effective_from.")

    def material_identity(self) -> str:
        return _canonical_json({
            "parameter_name": self.parameter_name,
            "parameter_value": _canonical_identity_value(self.parameter_value),
            "unit": _canonical_identity_value(self.unit),
            "formula": _canonical_identity_value(self.formula),
            "bounds": _canonical_identity_value(self.bounds),
            "constraints": _canonical_identity_value(self.constraints),
            "source": _canonical_identity_value(self.source),
            "extraction_method": _canonical_identity_value(self.extraction_method),
            "effective_from": _identity_datetime(self.effective_from),
            "effective_until": _identity_datetime(self.effective_until),
            "semantic_context": _canonical_identity_value(self.semantic_context),
        })


@dataclass(frozen=True)
class ParameterSetVersion:
    model_version: str
    version_key: str
    effective_from: Optional[datetime]
    records: Tuple[ParameterRecord, ...]
    effective_until: Optional[datetime] = None

    def __post_init__(self) -> None:
        _validate_effective_from(self.effective_from)
        _validate_effective_from(self.effective_until)
        if not isinstance(self.model_version, str) or not self.model_version.strip():
            raise ValueError("model_version must be a non-empty string.")
        if not isinstance(self.version_key, str) or not self.version_key.strip():
            raise ValueError("version_key must be a non-empty string.")
        # Normalise any sequence to a tuple so a caller's list cannot mutate the set later.
        records = tuple(self.records)
        if any(not isinstance(record, ParameterRecord) for record in records):
            raise TypeError("records must contain only ParameterRecord instances.")
        object.__setattr__(self, "records", records)
        if self.effective_from is not None and self.effective_until is not None:
            if normalize_datetime(self.effective_until) <= normalize_datetime(self.effective_from):
                raise ValueError("version effective_until must be later than effective_from.")
        # Establish canonical identity at construction; unknown values cannot
        # enter a published version and later acquire an unstable fingerprint.
        self.material_identity()

    def material_identity(self) -> str:
        record_identities = sorted(record.material_identity() for record in self.records)
        return _canonical_json({
            "model_version": self.model_version,
            "effective_from": _identity_datetime(self.effective_from),
            "effective_until": _identity_datetime(self.effective_until),
            "records": record_identities,
        })

    @property
    def material_fingerprint(self) -> str:
        return hashlib.sha256(self.material_identity().encode("utf-8")).hexdigest()

    def canonical_definition(self) -> str:
        descriptions = sorted(
            (record.parameter_name, record.description) for record in self.records
        )
        return _canonical_json({
            "version_key": self.version_key,
            "material_identity": self.material_identity(),
            "descriptions": descriptions,
        })


def _rec(name: str, value: object, description: str) -> ParameterRecord:
    return ParameterRecord(
        parameter_name=name,
        parameter_value=copy.deepcopy(value),
        effective_from=None,
        description=description + " " + _UNVERSIONED_GENESIS_NOTE,
    )


def _genesis_records() -> Tuple[ParameterRecord, ...]:
    return (
        _rec("SCENARIO_WEIGHTS.bear", SCENARIO_WEIGHTS["bear"], "Bear prior probability weight."),
        _rec("SCENARIO_WEIGHTS.base", SCENARIO_WEIGHTS["base"], "Base prior probability weight."),
        _rec("SCENARIO_WEIGHTS.bull", SCENARIO_WEIGHTS["bull"], "Bull prior probability weight."),
        _rec("SCENARIO_PE_MULTIPLIER.bear", SCENARIO_PE_MULTIPLIER["bear"], "Neutral bear multiple (intentionally 1.00)."),
        _rec("SCENARIO_PE_MULTIPLIER.base", SCENARIO_PE_MULTIPLIER["base"], "Neutral base multiple (intentionally 1.00)."),
        _rec("SCENARIO_PE_MULTIPLIER.bull", SCENARIO_PE_MULTIPLIER["bull"], "Neutral bull multiple (intentionally 1.00)."),
        _rec("PROBABILITY_EVIDENCE_FAMILIES", PROBABILITY_EVIDENCE_FAMILIES, "Family-level evidence channels aggregated before this contract."),
        _rec("PROBABILITY_EVIDENCE_BLEND", PROBABILITY_EVIDENCE_BLEND, "Family-mean blend weight."),
        _rec("SCENARIO_MULTIPLE_MAX_ABS_ADJUSTMENT", SCENARIO_MULTIPLE_MAX_ABS_ADJUSTMENT, "Bound on explicit scenario multiple adjustments."),
        _rec("SCENARIO_MULTIPLE_POLICY_VERSION", SCENARIO_MULTIPLE_POLICY_VERSION, "Scenario-multiple policy identifier."),
        _rec("VALUATION_THRESHOLDS.very_attractive_expected_upside", VALUATION_THRESHOLDS["very_attractive_expected_upside"], "Status band gate; engine constant, spec-unratified (D9)."),
        _rec("VALUATION_THRESHOLDS.very_attractive_base_upside", VALUATION_THRESHOLDS["very_attractive_base_upside"], "Status band gate; engine constant, spec-unratified (D9)."),
        _rec("VALUATION_THRESHOLDS.attractive_expected_upside", VALUATION_THRESHOLDS["attractive_expected_upside"], "Status band gate; engine constant, spec-unratified (D9)."),
        _rec("VALUATION_THRESHOLDS.attractive_base_upside", VALUATION_THRESHOLDS["attractive_base_upside"], "Status band gate; engine constant, spec-unratified (D9)."),
        _rec("VALUATION_THRESHOLDS.expensive_expected_upside", VALUATION_THRESHOLDS["expensive_expected_upside"], "Status band gate; engine constant, spec-unratified (D9)."),
        _rec("VALUATION_THRESHOLDS.expensive_base_upside", VALUATION_THRESHOLDS["expensive_base_upside"], "Status band gate; engine constant, spec-unratified (D9)."),
        _rec("VALUATION_THRESHOLDS.very_expensive_expected_upside", VALUATION_THRESHOLDS["very_expensive_expected_upside"], "Status band gate; engine constant, spec-unratified (D9)."),
        _rec("VALUATION_THRESHOLDS.very_expensive_base_upside", VALUATION_THRESHOLDS["very_expensive_base_upside"], "Status band gate; engine constant, spec-unratified (D9)."),
        _rec("CONFIDENCE_THRESHOLDS.very_high", CONFIDENCE_THRESHOLDS["very_high"], "Confidence label gate; engine constant, spec-unratified (D9)."),
        _rec("CONFIDENCE_THRESHOLDS.high", CONFIDENCE_THRESHOLDS["high"], "Confidence label gate; engine constant, spec-unratified (D9)."),
        _rec("CONFIDENCE_THRESHOLDS.moderate", CONFIDENCE_THRESHOLDS["moderate"], "Confidence label gate; engine constant, spec-unratified (D9)."),
        _rec("CONFIDENCE_THRESHOLDS.low", CONFIDENCE_THRESHOLDS["low"], "Confidence label gate; engine constant, spec-unratified (D9)."),
        _rec("RISK_THRESHOLDS.extreme_confidence", RISK_THRESHOLDS["extreme_confidence"], "Risk grade gate; engine constant, spec-unratified (D9)."),
        _rec("RISK_THRESHOLDS.high_scenario_dispersion", RISK_THRESHOLDS["high_scenario_dispersion"], "Risk grade gate; engine constant, spec-unratified (D9)."),
        _rec("RISK_THRESHOLDS.high_bear_downside", RISK_THRESHOLDS["high_bear_downside"], "Risk grade gate; engine constant, spec-unratified (D9)."),
        _rec("RISK_THRESHOLDS.medium_confidence", RISK_THRESHOLDS["medium_confidence"], "Risk grade gate; engine constant, spec-unratified (D9)."),
        _rec("RISK_THRESHOLDS.medium_bear_downside", RISK_THRESHOLDS["medium_bear_downside"], "Risk grade gate; engine constant, spec-unratified (D9)."),
        _rec("ALERT_THRESHOLDS.high_scenario_dispersion", ALERT_THRESHOLDS["high_scenario_dispersion"], "Alert trigger; engine constant, spec-unratified (D9)."),
        _rec("ALERT_THRESHOLDS.low_forecast_reliability", ALERT_THRESHOLDS["low_forecast_reliability"], "Alert trigger; engine constant, spec-unratified (D9)."),
        _rec("ALERT_THRESHOLDS.benchmark_divergence_ratio", ALERT_THRESHOLDS["benchmark_divergence_ratio"], "Alert trigger; engine constant, spec-unratified (D9)."),
        _rec("ALERT_THRESHOLDS.historical_divergence_ratio", ALERT_THRESHOLDS["historical_divergence_ratio"], "Alert trigger; engine constant, spec-unratified (D9)."),
        _rec("ALERT_THRESHOLDS.industry_divergence_ratio", ALERT_THRESHOLDS["industry_divergence_ratio"], "Alert trigger; engine constant, spec-unratified (D9)."),
        _rec("ALERT_THRESHOLDS.high_dependence_share", ALERT_THRESHOLDS["high_dependence_share"], "Declared but unwired dead definition; must not be activated without D2 (P27)."),
        _rec("SENSITIVITY_PERTURBATION", SENSITIVITY_PERTURBATION, "Driver-impact shock size; not approved for flip detection (P27)."),
        _rec("MIN_INDUSTRY_PEERS", MIN_INDUSTRY_PEERS, "Minimum valid forward peers for industry benchmark selection."),
        _rec("MODEL_VERSION", MODEL_VERSION, "Build identifier stamped on every result; not a registry."),
        _rec("CONTRACT_VERSION", CONTRACT_VERSION, "Contract identifier stamped on every result; not a registry."),
        _rec("INDUSTRY_TARGET_PE", INDUSTRY_TARGET_PE, "Retained empty for backward compatibility; unused in V1."),
        *(_rec(f"SCORE_DEFAULTS.{k}", v, "Engine input fallback score.") for k, v in SCORE_DEFAULTS.items()),
        *(_rec(f"SCORE_BOUNDS.{k}", v, "Engine score clamp bound.") for k, v in SCORE_BOUNDS.items()),
        *(_rec(f"CONFIDENCE_COMPONENT_WEIGHTS.{k}", v, "Confidence component weight.") for k, v in CONFIDENCE_COMPONENT_WEIGHTS.items()),
        *(_rec(f"BENCHMARK_CONFIDENCE_SCORES.{k}", v, "Benchmark availability confidence score.") for k, v in BENCHMARK_CONFIDENCE_SCORES.items()),
        *(_rec(f"DISPERSION_PENALTY.{k}", v, "Confidence dispersion penalty setting.") for k, v in DISPERSION_PENALTY.items()),
        *(_rec(f"DRIVER_UNCERTAINTY_WEIGHTS.{k}", v, "Driver uncertainty weight.") for k, v in DRIVER_UNCERTAINTY_WEIGHTS.items()),
        _rec("DRIVER_NORMALIZATION_FLOOR", DRIVER_NORMALIZATION_FLOOR, "Driver impact normalization floor."),
        *(_rec(f"OUTPUT_PRECISION.{k}", v, "Output rounding precision.") for k, v in OUTPUT_PRECISION.items()),
    )


GENESIS_VERSION = ParameterSetVersion(
    model_version=MODEL_VERSION,
    version_key=GENESIS_VERSION_KEY,
    effective_from=None,
    records=_genesis_records(),
)


def live_genesis_parameter_set() -> ParameterSetVersion:
    """Return the stable import-time Genesis version (compatibility API)."""
    return GENESIS_VERSION


@dataclass(frozen=True)
class ParameterMetadataAuditEvent:
    """Immutable audit entry for a presentation-only description update."""

    version_key: str
    parameter_name: str
    previous_description: str
    new_description: str
    actor: str
    reason: str
    recorded_at: datetime

    def __post_init__(self) -> None:
        for field_name in ("version_key", "parameter_name", "actor", "reason"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} must be a non-empty string.")
        if not isinstance(self.previous_description, str) or not isinstance(self.new_description, str):
            raise TypeError("metadata audit descriptions must be strings.")
        if not isinstance(self.recorded_at, datetime):
            raise TypeError("recorded_at must be a timezone-aware datetime.")
        if self.recorded_at.tzinfo is None or self.recorded_at.utcoffset() is None:
            raise ValueError("recorded_at must be timezone-aware.")
        object.__setattr__(self, "recorded_at", normalize_datetime(self.recorded_at))


@dataclass(frozen=True)
class ParameterRegistry:
    """Immutable registry snapshot.

    Construct this type to load an initial registry snapshot. For changes to an
    already published snapshot use ``register_version`` or
    ``update_descriptive_metadata`` so key conflicts and metadata audit cannot
    be silently bypassed.
    """

    versions: Tuple[ParameterSetVersion, ...] = (GENESIS_VERSION,)
    metadata_audit: Tuple[ParameterMetadataAuditEvent, ...] = ()

    def __post_init__(self) -> None:
        # T4-1: exact-key resolution is only meaningful when keys are unique.
        versions = tuple(self.versions)
        if any(not isinstance(version, ParameterSetVersion) for version in versions):
            raise ParameterRegistryInvalidError(
                "versions must contain only ParameterSetVersion instances."
            )
        seen = set()
        duplicated = set()
        for version in versions:
            key = version.version_key
            if key in seen:
                duplicated.add(key)
            seen.add(key)
        if duplicated:
            raise ParameterRegistryInvalidError(
                "Duplicate version_key in ParameterRegistry: "
                + ", ".join(repr(key) for key in sorted(duplicated, key=repr))
                + "; version keys must be unique."
            )
        object.__setattr__(self, "versions", versions)
        events = tuple(self.metadata_audit)
        if any(not isinstance(event, ParameterMetadataAuditEvent) for event in events):
            raise ParameterRegistryInvalidError(
                "metadata_audit must contain only ParameterMetadataAuditEvent instances."
            )
        object.__setattr__(self, "metadata_audit", events)

    def register_version(self, version: ParameterSetVersion) -> "ParameterRegistry":
        """Return a new registry with ``version``; never replace a published key.

        Registering an exactly identical definition is an explicit no-op. Any
        same-key content difference is rejected; computational changes require
        an independent version key and metadata changes must use the audited
        descriptive-metadata API.
        """
        if not isinstance(version, ParameterSetVersion):
            raise TypeError("version must be a ParameterSetVersion instance.")
        existing = next((item for item in self.versions if item.version_key == version.version_key), None)
        if existing is not None:
            if existing.canonical_definition() == version.canonical_definition():
                return self
            if existing.material_identity() == version.material_identity():
                raise ParameterVersionConflictError(
                    f"Description change for published version {version.version_key!r} "
                    "must use update_descriptive_metadata with an audit reason."
                )
            raise ParameterVersionConflictError(
                f"Published version_key {version.version_key!r} cannot be reused for "
                "different material content; create a new immutable version with an independent key."
            )
        return ParameterRegistry(
            versions=self.versions + (version,),
            metadata_audit=self.metadata_audit,
        )

    def update_descriptive_metadata(
        self,
        version_key: str,
        parameter_name: str,
        description: str,
        *,
        actor: str,
        reason: str,
        recorded_at: datetime,
    ) -> "ParameterRegistry":
        """Return a new snapshot with a description-only, auditable update.

        Computational definitions and version identity are preserved. The old
        registry and version remain untouched; the new registry carries an
        append-only before/after audit event.
        """
        if not isinstance(description, str):
            raise TypeError("description must be a string.")
        version = next((item for item in self.versions if item.version_key == version_key), None)
        if version is None:
            raise KeyError(f"Unknown Stage 7 parameter version: {version_key!r}.")
        matches = [index for index, record in enumerate(version.records) if record.parameter_name == parameter_name]
        if len(matches) != 1:
            raise ParameterRegistryInvalidError(
                f"Expected exactly one record named {parameter_name!r} in version {version_key!r}."
            )
        index = matches[0]
        previous = version.records[index]
        if previous.description == description:
            return self
        event = ParameterMetadataAuditEvent(
            version_key=version_key,
            parameter_name=parameter_name,
            previous_description=previous.description,
            new_description=description,
            actor=actor,
            reason=reason,
            recorded_at=recorded_at,
        )
        updated_record = replace(previous, description=description)
        updated_records = version.records[:index] + (updated_record,) + version.records[index + 1:]
        updated_version = replace(version, records=updated_records)
        updated_versions = tuple(
            updated_version if item.version_key == version_key else item
            for item in self.versions
        )
        return ParameterRegistry(
            versions=updated_versions,
            metadata_audit=self.metadata_audit + (event,),
        )


DEFAULT_REGISTRY = ParameterRegistry()


def resolve_parameter_set(
    version_key: str,
    registry: ParameterRegistry = DEFAULT_REGISTRY,
) -> ParameterSetVersion:
    """Return the exact versioned parameter set for ``version_key``.

    Missing keys raise ``KeyError`` — silently falling back to the current
    version is forbidden, so absence is always explicit and loud.
    """
    if not isinstance(registry, ParameterRegistry):
        raise TypeError("registry must be a ParameterRegistry instance.")
    for version in registry.versions:
        if version.version_key == version_key:
            return version
    raise KeyError(f"Unknown Stage 7 parameter version: {version_key!r}.")


def resolve_parameter_set_as_of(
    as_of: Optional[datetime],
    registry: ParameterRegistry = DEFAULT_REGISTRY,
) -> ParameterSetVersion:
    """Select the parameter version effective at ``as_of`` — deterministically.

    No approved evidence schema currently exists for validating effective
    dates. Therefore any dated candidate fails closed; ``effective_from`` by
    itself is not proof of historical validity. Undated records (including
    Genesis) never stand in for history. ``as_of=None`` also raises because
    selection without an explicit instant is undefined.
    """
    if not isinstance(registry, ParameterRegistry):
        raise TypeError("registry must be a ParameterRegistry instance.")
    if as_of is None:
        raise LookupError(
            "Stage 7 parameter as-of selection requires an as-of instant; "
            "refusing to guess one."
        )
    moment = normalize_datetime(as_of)
    dated = [version for version in registry.versions if version.effective_from is not None]
    if dated:
        raise ParameterEffectiveDateEvidenceError(
            "Historical parameter selection is disabled: no approved, traceable "
            "effective-date evidence contract is available; effective_from alone "
            "cannot establish historical validity."
        )
    raise LookupError(
        f"No dated Stage 7 parameter version covers as_of={moment.isoformat()}; "
        "historical selection requires an R8 evidence-validated version (Genesis "
        "is undated and never stands in for history)."
    )


# ---------------------------------------------------------------------------
# Final P35 — consumed-parameter object and explicit selection (mechanism only)
# ---------------------------------------------------------------------------

class ParameterSetInvalidError(ValueError):
    """A selected parameter set lacks, duplicates, or malforms a consumed record.

    There is deliberately NO fallback to module constants or to another version.
    """


# Literals still hard-coded in ``engine.py`` formulas. They have no registry
# record and their ownership is not confirmed by the specification, so they are
# NOT governed by a parameter set; they are listed so audit metadata cannot
# imply that the snapshot covers them.
LITERALS_OUTSIDE_REGISTRY: Tuple[str, ...] = ()

_GROUP_SPECS: Dict[str, Tuple[str, Tuple[str, ...]]] = {
    "score_defaults": ("SCORE_DEFAULTS", ("reliability", "probability_confidence", "data_quality")),
    "score_bounds": ("SCORE_BOUNDS", ("minimum", "maximum")),
    "confidence_component_weights": ("CONFIDENCE_COMPONENT_WEIGHTS", ("reliability", "probability", "quality", "benchmark")),
    "benchmark_confidence_scores": ("BENCHMARK_CONFIDENCE_SCORES", ("available", "unavailable")),
    "dispersion_penalty": ("DISPERSION_PENALTY", ("multiplier", "maximum")),
    "driver_uncertainty_weights": ("DRIVER_UNCERTAINTY_WEIGHTS", ("reliability", "probability", "quality")),
    "output_precision": ("OUTPUT_PRECISION", ("pe", "driver", "confidence", "fair_value")),
    "scenario_weights": ("SCENARIO_WEIGHTS", ("bear", "base", "bull")),
    "valuation_thresholds": (
        "VALUATION_THRESHOLDS",
        (
            "very_attractive_expected_upside", "very_attractive_base_upside",
            "attractive_expected_upside", "attractive_base_upside",
            "expensive_expected_upside", "expensive_base_upside",
            "very_expensive_expected_upside", "very_expensive_base_upside",
        ),
    ),
    "confidence_thresholds": ("CONFIDENCE_THRESHOLDS", ("very_high", "high", "moderate", "low")),
    "risk_thresholds": (
        "RISK_THRESHOLDS",
        ("extreme_confidence", "high_scenario_dispersion", "high_bear_downside",
         "medium_confidence", "medium_bear_downside"),
    ),
    "alert_thresholds": (
        "ALERT_THRESHOLDS",
        ("high_scenario_dispersion", "low_forecast_reliability", "benchmark_divergence_ratio",
         "historical_divergence_ratio", "industry_divergence_ratio"),
    ),
}
_SCALAR_NAMES: Tuple[str, ...] = (
    "PROBABILITY_EVIDENCE_BLEND",
    "SCENARIO_MULTIPLE_MAX_ABS_ADJUSTMENT",
    "SENSITIVITY_PERTURBATION",
    "MIN_INDUSTRY_PEERS",
    "DRIVER_NORMALIZATION_FLOOR",
)
_STRING_NAMES: Tuple[str, ...] = ("SCENARIO_MULTIPLE_POLICY_VERSION", "MODEL_VERSION", "CONTRACT_VERSION")
_FAMILIES_NAME = "PROBABILITY_EVIDENCE_FAMILIES"


def _number(name: str, value: object) -> object:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ParameterSetInvalidError(f"Parameter {name!r} must be a finite number, got {value!r}.")
    return value


@dataclass(frozen=True)
class ConsumedParameters:
    """Immutable view of the parameter values the valuation actually consumes.

    The engine reads ONLY from this object for registry-governed values, and the
    audit snapshot is produced from the same ``values`` mapping, so recorded and
    consumed values cannot disagree.
    """

    version_key: str
    set_model_version: str
    effective_from: Optional[datetime]
    effective_until: Optional[datetime]
    material_fingerprint: str
    values: Mapping[str, object]
    consumed_names: Tuple[str, ...]
    recorded_not_consumed_names: Tuple[str, ...]
    scenario_weights: Mapping[str, object]
    valuation_thresholds: Mapping[str, object]
    confidence_thresholds: Mapping[str, object]
    risk_thresholds: Mapping[str, object]
    alert_thresholds: Mapping[str, object]
    probability_evidence_blend: object
    probability_evidence_families: Tuple[str, ...]
    scenario_multiple_max_abs_adjustment: object
    scenario_multiple_policy_version: str
    sensitivity_perturbation: object
    min_industry_peers: object
    model_version: str
    contract_version: str
    score_defaults: Mapping[str, object]
    score_bounds: Mapping[str, object]
    confidence_component_weights: Mapping[str, object]
    benchmark_confidence_scores: Mapping[str, object]
    dispersion_penalty: Mapping[str, object]
    driver_uncertainty_weights: Mapping[str, object]
    output_precision: Mapping[str, object]
    driver_normalization_floor: object

    def snapshot(self) -> Dict[str, object]:
        """Fresh plain (dict/list) deep copy of every recorded value.

        Mutating it cannot alter this object; nested frozen values are thawed so
        the audit payload keeps its original, serializable shape.
        """
        return {name: thaw_parameter_value(value) for name, value in self.values.items()}


def consume_parameter_set(version: ParameterSetVersion) -> ConsumedParameters:
    """Validate ``version`` and freeze the values the valuation will consume.

    Missing, duplicated or non-numeric consumed records raise
    ``ParameterSetInvalidError``; nothing is ever filled from module constants.
    """
    if not isinstance(version, ParameterSetVersion):
        raise TypeError("version must be a ParameterSetVersion instance.")
    values: Dict[str, object] = {}
    for record in version.records:
        if record.parameter_name in values:
            raise ParameterSetInvalidError(
                f"Duplicate parameter {record.parameter_name!r} in version {version.version_key!r}."
            )
        values[record.parameter_name] = freeze_parameter_value(record.parameter_value)

    consumed: list = []
    groups: Dict[str, Mapping[str, object]] = {}
    missing: list = []
    for attr, (prefix, keys) in _GROUP_SPECS.items():
        group: Dict[str, object] = {}
        for key in keys:
            full = f"{prefix}.{key}"
            consumed.append(full)
            if full not in values:
                missing.append(full)
            else:
                group[key] = _number(full, values[full])
        groups[attr] = MappingProxyType(group)
    for name in _SCALAR_NAMES + _STRING_NAMES + (_FAMILIES_NAME,):
        consumed.append(name)
        if name not in values:
            missing.append(name)
    if missing:
        raise ParameterSetInvalidError(
            f"Parameter set {version.version_key!r} is missing consumed records: {sorted(missing)}."
        )
    scalars = {name: _number(name, values[name]) for name in _SCALAR_NAMES}
    strings = {}
    for name in _STRING_NAMES:
        if not isinstance(values[name], str) or not values[name].strip():
            raise ParameterSetInvalidError(f"Parameter {name!r} must be a non-empty string.")
        strings[name] = values[name]
    families = values[_FAMILIES_NAME]
    if (
        not isinstance(families, (tuple, list))
        or not families
        or not all(isinstance(item, str) and item.strip() for item in families)
    ):
        raise ParameterSetInvalidError(f"Parameter {_FAMILIES_NAME!r} must be a non-empty sequence of strings.")
    for key, precision in groups["output_precision"].items():
        if isinstance(precision, bool) or not isinstance(precision, int) or precision < 0 or precision > 12:
            raise ParameterSetInvalidError(f"Parameter OUTPUT_PRECISION.{key} must be an integer from 0 to 12.")

    consumed_names = tuple(sorted(consumed))
    return ConsumedParameters(
        version_key=version.version_key,
        set_model_version=version.model_version,
        effective_from=version.effective_from,
        effective_until=version.effective_until,
        material_fingerprint=version.material_fingerprint,
        values=MappingProxyType(values),
        consumed_names=consumed_names,
        recorded_not_consumed_names=tuple(sorted(set(values) - set(consumed_names))),
        scenario_weights=groups["scenario_weights"],
        valuation_thresholds=groups["valuation_thresholds"],
        confidence_thresholds=groups["confidence_thresholds"],
        risk_thresholds=groups["risk_thresholds"],
        alert_thresholds=groups["alert_thresholds"],
        probability_evidence_blend=scalars["PROBABILITY_EVIDENCE_BLEND"],
        probability_evidence_families=tuple(families),
        scenario_multiple_max_abs_adjustment=scalars["SCENARIO_MULTIPLE_MAX_ABS_ADJUSTMENT"],
        scenario_multiple_policy_version=strings["SCENARIO_MULTIPLE_POLICY_VERSION"],
        sensitivity_perturbation=scalars["SENSITIVITY_PERTURBATION"],
        min_industry_peers=scalars["MIN_INDUSTRY_PEERS"],
        model_version=strings["MODEL_VERSION"],
        contract_version=strings["CONTRACT_VERSION"],
        score_defaults=groups["score_defaults"],
        score_bounds=groups["score_bounds"],
        confidence_component_weights=groups["confidence_component_weights"],
        benchmark_confidence_scores=groups["benchmark_confidence_scores"],
        dispersion_penalty=groups["dispersion_penalty"],
        driver_uncertainty_weights=groups["driver_uncertainty_weights"],
        output_precision=groups["output_precision"],
        driver_normalization_floor=scalars["DRIVER_NORMALIZATION_FLOOR"],
    )


def select_parameter_set_for_valuation(
    parameter_registry: Optional[ParameterRegistry] = None,
    parameter_as_of: Optional[datetime] = None,
    parameter_version_key: Optional[str] = None,
) -> Tuple[ParameterSetVersion, Dict[str, object]]:
    """Choose the parameter set for one valuation, with truthful provenance.

    * ``parameter_version_key`` supplied: resolve that exact key from the
      selected registry. This is explicit version selection only; it does not
      verify effective-date evidence or claim point-in-time validity.
    * Neither registry nor as-of argument supplied (legacy): fixed Genesis snapshot, labelled
      ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
      This never claims historical validity.
    * Either argument supplied: explicit effective-dated selection through
      ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
      overlapping registry, or a registry holding only undated genesis raises
      ``LookupError`` — no silent fallback to genesis or to a newer version.

    Which date governs selection (cutoff, valuation date, other) is the
    unresolved R8/D9 decision, so the as-of instant is never inferred here; the
    caller supplies it and provenance records it as caller-supplied.
    """
    if parameter_version_key is not None:
        if not isinstance(parameter_version_key, str) or not parameter_version_key.strip():
            raise ValueError("parameter_version_key must be a non-empty string.")
        if parameter_as_of is not None:
            raise ValueError(
                "parameter_version_key cannot be combined with parameter_as_of; "
                "explicit version selection does not perform PIT selection."
            )
        registry = DEFAULT_REGISTRY if parameter_registry is None else parameter_registry
        version = resolve_parameter_set(parameter_version_key, registry)
        return version, {
            "mode": "EXPLICIT_VERSION_KEY",
            "point_in_time_selection_applied": False,
            "as_of_requested": None,
            "as_of_source": None,
            "module_constants_modified_since_import": None,
            "caveat": (
                "The caller selected this exact version_key. Effective-date validity "
                "and point-in-time eligibility were NOT verified."
            ),
        }
    if parameter_registry is None and parameter_as_of is None:
        live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
        import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
        return GENESIS_VERSION, {
            "mode": "FIXED_GENESIS_LEGACY",
            "point_in_time_selection_applied": False,
            "as_of_requested": None,
            "as_of_source": None,
            "module_constants_modified_since_import": live_values != import_values,
            "caveat": (
                "Undated genesis constants; temporal validity for historical "
                "valuation is NOT verified (R8/D9 pending)."
            ),
        }
    registry = DEFAULT_REGISTRY if parameter_registry is None else parameter_registry
    version = resolve_parameter_set_as_of(parameter_as_of, registry)
    return version, {
        "mode": "AS_OF_EFFECTIVE_DATED",
        "point_in_time_selection_applied": True,
        "as_of_requested": normalize_datetime(parameter_as_of).isoformat(),
        "as_of_source": "CALLER_SUPPLIED",
        "module_constants_modified_since_import": None,
        "caveat": None,
    }
