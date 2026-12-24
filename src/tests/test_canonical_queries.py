from dataclasses import replace
from datetime import datetime

from src.forecast.canonical_queries import (
    CanonicalFactAtCutoff, CanonicalQueryError, derive_standalone_quarters,
    load_canonical_financial_facts,
)


def _ytd(month, end_day, value, version):
    return CanonicalFactAtCutoff(
        company_id=1, report_type_id="PERIODIC_FINANCIAL", metric_id=7,
        period_id=month, temporal_type="DURATION",
        start_jalali=(1404, 1, 1), end_jalali=(1404, month, end_day),
        duration_basis="YTD", value_integer=value, value_state="REPORTED_VALUE",
        value_conversion_policy="BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1",
        scenario="ACTUAL", source_unit="unit-rial", source_currency="currency-irr",
        source_scale="scale-unit", report_version_id=version,
        publication_datetime=datetime(2025, 1, month), is_audited=True,
        is_restated=False, dimensions=(), source_identity="source", revision_identity=str(version),
        source_coordinate=f"B{month}",
    )


def test_standalone_quarters_are_exact_runtime_differences_with_both_provenances():
    quarters = derive_standalone_quarters([
        _ytd(3, 31, 100, 11), _ytd(6, 31, 250, 12), _ytd(9, 30, 410, 13),
    ])
    assert [(item.quarter_number, item.value_integer) for item in quarters] == [
        (1, 100), (2, 150), (3, 160),
    ]
    assert quarters[1].source_report_version_ids == (11, 12)
    assert quarters[2].period_start_jalali == (1404, 7, 1)


def test_standalone_derivation_requires_a_contiguous_cumulative_chain():
    quarters = derive_standalone_quarters([_ytd(3, 31, 100, 11), _ytd(9, 30, 410, 13)])
    assert [(item.quarter_number, item.value_integer) for item in quarters] == [(1, 100)]


def test_standalone_derivation_ignores_other_report_types_and_temporal_bases():
    monthly = _ytd(3, 31, 100, 11)
    standalone = replace(monthly, report_type_id="MONTHLY_ACTIVITY")
    assert derive_standalone_quarters([standalone]) == []


class _ScalarRows:
    def __init__(self, rows):
        self.rows = rows

    def scalars(self):
        return self

    def all(self):
        return self.rows


def test_canonical_financial_query_rejects_non_datetime_cutoff():
    try:
        load_canonical_financial_facts(object(), 1, cutoff=None)
    except CanonicalQueryError as exc:
        assert str(exc) == "CANONICAL_CUTOFF_INVALID"
    else:
        raise AssertionError("a non-datetime PIT cutoff must fail closed")


def test_unknown_canonical_report_version_flags_fail_closed():
    from types import SimpleNamespace

    for is_audited, is_restated in ((None, False), (False, None)):
        version = SimpleNamespace(
            is_audited=is_audited, is_restated=is_restated,
        )
        session = SimpleNamespace(
            execute=lambda _statement: _ScalarRows([version]),
        )
        try:
            load_canonical_financial_facts(
                session, 1, cutoff=datetime(2025, 1, 1),
            )
        except CanonicalQueryError as exc:
            assert str(exc) == "CANONICAL_VERSION_FLAGS_UNKNOWN"
        else:
            raise AssertionError("unknown audit/restatement state must fail closed")



def test_unknown_flags_in_unrequested_report_type_do_not_block_scoped_query():
    class ScopedSession:
        def __init__(self):
            self.statement = None

        def execute(self, statement):
            self.statement = statement
            # The database applies the requested report-type predicate before
            # returning versions; the unrelated UNKNOWN row is therefore absent.
            sql = str(statement)
            assert "canonical_reports.report_type_id" in sql
            return _ScalarRows([])

    session = ScopedSession()
    assert load_canonical_financial_facts(
        session, 1, cutoff=datetime(2025, 1, 1),
        report_type_id="PERIODIC_FINANCIAL",
    ) == []


def test_unknown_flags_within_requested_report_type_still_fail_closed():
    from types import SimpleNamespace

    unknown_version = SimpleNamespace(
        is_audited=None, is_restated=False,
    )

    class ScopedSession:
        def __init__(self):
            self.statement = None

        def execute(self, statement):
            self.statement = statement
            assert "canonical_reports.report_type_id" in str(statement)
            return _ScalarRows([unknown_version])

    session = ScopedSession()
    try:
        load_canonical_financial_facts(
            session, 1, cutoff=datetime(2025, 1, 1),
            report_type_id="PERIODIC_FINANCIAL",
        )
    except CanonicalQueryError as exc:
        assert str(exc) == "CANONICAL_VERSION_FLAGS_UNKNOWN"
    else:
        raise AssertionError("unknown flags in the requested report type must fail closed")
