from datetime import datetime, timedelta
from types import SimpleNamespace

import jdatetime
import pytest

from src.forecast.canonical_adapter import CanonicalMetricBinding, CanonicalReadError
from src.forecast.canonical_queries import CanonicalFactAtCutoff
from src.kpi.canonical_adapter import (
    STAGE6_INPUT_KEYS, build_stage6_input,
    calculate_stage6_kpis_from_canonical,
)

_PERIOD = (1404, 6, 31)
_APPROVED_KEYS = ("nii", "nim", "loan_growth", "deposit_growth", "npl")


def _bindings():
    return {
        key: CanonicalMetricBinding(
            input_key=key, metric_id=metric_id, temporal_type="DURATION",
            duration_basis="YTD", source_unit="unit-rial" if key == "nii" else "unit-percent",
            source_currency="currency-irr" if key == "nii" else "currency-none",
            source_scale="scale-unit", period_end_jalali=_PERIOD,
        )
        for metric_id, key in enumerate(_APPROVED_KEYS, 1)
    }


def _fact(binding, value, version, *, end=None, start_month=1, state="REPORTED_VALUE",
          unit=None, dimensions=None, report_type="PERIODIC_FINANCIAL", company_id=7):
    end = end or binding.period_end_jalali
    return CanonicalFactAtCutoff(
        company_id=company_id, report_type_id=report_type, metric_id=binding.metric_id,
        period_id=100 + version, temporal_type=binding.temporal_type,
        start_jalali=(1404, start_month, 1), end_jalali=end,
        duration_basis=binding.duration_basis, value_integer=value,
        value_state=state, scenario="ACTUAL",
        value_conversion_policy=(
            "BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1"
            if binding.input_key == "nii" else "BANK_NON_MONETARY_NO_SCALE_V1"
        ),
        source_unit=unit or binding.source_unit, source_currency=binding.source_currency,
        source_scale=binding.source_scale, report_version_id=version,
        publication_datetime=datetime(2025, 1, 1) + timedelta(days=version - 1),
        is_audited=True, is_restated=False,
        dimensions=binding.dimensions if dimensions is None else dimensions,
        source_identity="source", revision_identity=str(version), source_coordinate="C5",
    )


def _adapt(facts, bindings, *, period_end=_PERIOD, fiscal_start=1):
    return build_stage6_input(
        facts, bindings, company_id=7, period_id=22, period_end_jalali=period_end,
        fiscal_year_start_month=fiscal_start,
    )


def test_stage6_uses_exact_explicit_inputs_and_preserves_missing_zero_and_lineage():
    assert STAGE6_INPUT_KEYS == frozenset({"nii", "nim", "loan_growth", "deposit_growth", "npl"})
    bindings = _bindings()
    adapted = _adapt([
        _fact(bindings["nii"], 0, 1, state="REPORTED_VALUE"),
        _fact(bindings["nim"], None, 2, state="REPORTED_NULL"),
    ], bindings)
    assert adapted.financial_data["nii"] == 0
    assert adapted.quality_statuses["nii"] == "VALID"
    assert "nim" not in adapted.financial_data
    assert adapted.quality_statuses["nim"] == "MISSING"
    assert adapted.quality_statuses["npl"] == "MISSING"
    assert adapted.canonical_period_ids == {"nii": 101, "nim": 102}
    assert {ref.fact_key for ref in adapted.input_refs} == {"nii", "nim"}
    assert {ref.source for ref in adapted.input_refs} == {"canonical_financial_facts"}


def test_stage6_rejects_incomplete_unsupported_wrong_unit_and_ambiguous_mappings():
    bindings = _bindings()
    with pytest.raises(CanonicalReadError, match="CANONICAL_STAGE6_MAPPING_INCOMPLETE"):
        _adapt([], {key: value for key, value in bindings.items() if key != "nii"})
    unsupported = dict(bindings)
    unsupported["unapproved_key"] = CanonicalMetricBinding(
        "unapproved_key", 99, "DURATION", "unit-rial", "currency-irr", "scale-unit",
        duration_basis="YTD", period_end_jalali=_PERIOD,
    )
    with pytest.raises(CanonicalReadError, match="CANONICAL_STAGE6_INPUT_KEY_UNSUPPORTED"):
        _adapt([], unsupported)
    wrong_unit = _fact(bindings["nii"], 5, 4, unit="unit-guessed")
    with pytest.raises(CanonicalReadError, match="CANONICAL_FACT_METADATA_MISMATCH"):
        _adapt([wrong_unit], bindings)
    ambiguous = dict(bindings)
    ambiguous["nim"] = CanonicalMetricBinding(
        "nim", 1, "DURATION", "unit-rial", "currency-irr", "scale-unit",
        duration_basis="YTD", period_end_jalali=_PERIOD,
    )
    with pytest.raises(CanonicalReadError, match="CANONICAL_STAGE6_MAPPING_AMBIGUOUS"):
        _adapt([], ambiguous)


def test_stage6_rejects_cross_company_fact_rows():
    bindings = _bindings()
    with pytest.raises(CanonicalReadError, match="CANONICAL_COMPANY_MISMATCH"):
        _adapt([_fact(bindings["nii"], 99, 5, company_id=8)], bindings)


def test_stage6_checks_output_period_and_selected_unit_metadata():
    bindings = _bindings()
    bindings["nim"] = CanonicalMetricBinding(
        "nim", 2, "DURATION", "unit-percent", "currency-none", "scale-unit",
        duration_basis="YTD", period_end_jalali=(1404, 3, 31),
    )
    with pytest.raises(CanonicalReadError, match="CANONICAL_STAGE6_OUTPUT_PERIOD_MISMATCH"):
        _adapt([], bindings)
    with pytest.raises(CanonicalReadError, match="CANONICAL_STAGE6_OUTPUT_PERIOD_MISMATCH"):
        _adapt([], _bindings(), period_end=(1404, 3, 31))
    inconsistent_units = _bindings()
    inconsistent_units["npl"] = CanonicalMetricBinding(
        "npl", 5, "DURATION", "unit-ratio", "currency-none", "scale-unit",
        duration_basis="YTD", period_end_jalali=_PERIOD,
    )
    with pytest.raises(CanonicalReadError, match="CANONICAL_STAGE6_UNIT_CONTRACT_INCONSISTENT"):
        _adapt([], inconsistent_units)


def test_stage6_filters_monthly_facts_and_does_not_guess_dimensions():
    bindings = _bindings()
    bindings["nii"] = CanonicalMetricBinding(
        "nii", 1, "DURATION", "unit-rial", "currency-irr", "scale-unit",
        dimensions=(("consolidation", "consolidated"),), duration_basis="YTD",
        period_end_jalali=_PERIOD,
    )
    monthly = _fact(bindings["nii"], 12, 5, report_type="MONTHLY_ACTIVITY")
    wrong_dimensions = _fact(bindings["nii"], 20, 6, dimensions=())
    adapted = _adapt([monthly, wrong_dimensions], bindings)
    assert "nii" not in adapted.financial_data
    assert adapted.quality_statuses["nii"] == "MISSING"


def test_stage6_validates_ytd_start_against_approved_fiscal_month():
    bindings = _bindings()
    fact = _fact(bindings["nii"], 25, 7, start_month=1)
    with pytest.raises(CanonicalReadError, match="CANONICAL_STAGE5_YTD_PERIOD_INVALID"):
        _adapt([fact], bindings, fiscal_start=7)


def test_stage6_opt_in_loader_is_bank_only_and_queries_periodic_pit_facts(monkeypatch):
    from src.kpi import canonical_adapter

    bindings = _bindings()
    facts = [_fact(bindings["nii"], 250, 1)]
    seen = {}
    monkeypatch.setattr(canonical_adapter, "load_industry_code", lambda *_: "BANK")
    monkeypatch.setattr(
        canonical_adapter, "validate_active_bank_metric_bindings",
        lambda *_: {
            1: "CURRENCY_IRR", 2: "PERCENTAGE", 3: "PERCENTAGE",
            4: "PERCENTAGE", 5: "PERCENTAGE",
        },
    )
    monkeypatch.setattr(canonical_adapter, "load_approved_bank_fiscal_start_month", lambda *_: 1)

    def read(_session, company_id, **kwargs):
        seen["company_id"] = company_id
        seen.update(kwargs)
        return facts

    monkeypatch.setattr(canonical_adapter, "load_canonical_financial_facts", read)
    session = SimpleNamespace(get=lambda *_: SimpleNamespace(
        company_id=7, end_date=jdatetime.date(*_PERIOD).togregorian(),
    ))
    results, adapted = calculate_stage6_kpis_from_canonical(
        session, 7, period_id=22, period_end_jalali=_PERIOD,
        cutoff=datetime(2025, 8, 1), bindings=bindings,
    )
    assert seen["company_id"] == 7
    assert seen["report_type_id"] == "PERIODIC_FINANCIAL"
    assert seen["cutoff"] == datetime(2025, 8, 1)
    assert set(seen["metric_ids"]) == {1, 2, 3, 4, 5}
    assert adapted.input_refs and adapted.input_refs[0].fact_key == "nii"
    assert isinstance(results, list)


def test_stage6_opt_in_loader_rejects_non_bank_company(monkeypatch):
    from src.kpi import canonical_adapter

    monkeypatch.setattr(canonical_adapter, "load_industry_code", lambda *_: "NONBANK")
    with pytest.raises(CanonicalReadError, match="CANONICAL_BANK_COMPANY_REQUIRED"):
        calculate_stage6_kpis_from_canonical(
            object(), 7, period_id=22, period_end_jalali=_PERIOD,
            cutoff=datetime(2025, 8, 1), bindings=_bindings(),
        )


def test_stage6_rejects_zero_fallback_until_policy_is_approved():
    bindings = _bindings()
    with pytest.raises(CanonicalReadError, match="CANONICAL_ZERO_FALLBACK_UNSUPPORTED"):
        _adapt([_fact(bindings["nii"], 0, 1, state="ZERO_FALLBACK")], bindings)



@pytest.mark.parametrize(
    "period, expected_code",
    [
        (None, "CANONICAL_STAGE6_OUTPUT_PERIOD_INVALID"),
        (SimpleNamespace(company_id=8, end_date=jdatetime.date(*_PERIOD).togregorian()),
         "CANONICAL_STAGE6_OUTPUT_PERIOD_INVALID"),
        (SimpleNamespace(company_id=7, end_date=jdatetime.date(1404, 3, 31).togregorian()),
         "CANONICAL_STAGE6_OUTPUT_PERIOD_MISMATCH"),
    ],
)
def test_stage6_rejects_output_period_identity_mismatch(
        monkeypatch, period, expected_code):
    from src.kpi import canonical_adapter

    monkeypatch.setattr(canonical_adapter, "load_industry_code", lambda *_: "BANK")
    session = SimpleNamespace(get=lambda *_: period)
    with pytest.raises(CanonicalReadError, match=expected_code):
        calculate_stage6_kpis_from_canonical(
            session, 7, period_id=22, period_end_jalali=_PERIOD,
            cutoff=datetime(2025, 8, 1), bindings=_bindings(),
        )
