"""Contract coverage for the adapter's eight explicit outcomes (Task 016).

These tests are pure: they exercise the status vocabulary and the derivation
rules without a workbook, a template catalog, a database, or a session.
"""
from types import SimpleNamespace

import pytest

from src.ingestion.excel.adapter import (
    ACCEPTED_STATUSES,
    ADAPTER_STATUSES,
    ADMISSION_REJECTED,
    APPROVAL_REJECTED,
    CANDIDATE_REJECTED,
    CANONICAL_PLAN_READY,
    TEMPLATE_AMBIGUOUS,
    TEMPLATE_NOT_FOUND,
    WORKBOOK_ACCEPTED,
    WORKBOOK_REJECTED,
    ExcelAdapterDiagnostic,
    ExcelAdapterResult,
    _derive_status,
)


def _result(status, diagnostics=()):
    return ExcelAdapterResult(None, None, (), None, tuple(diagnostics), None, status)


def _observation(*, diagnostics=()):
    return SimpleNamespace(diagnostics=tuple(diagnostics))


def _match(status):
    return SimpleNamespace(status=status)


def test_status_vocabulary_is_closed_and_explicit():
    assert ADAPTER_STATUSES == frozenset({
        "WORKBOOK_ACCEPTED",
        "WORKBOOK_REJECTED",
        "TEMPLATE_NOT_FOUND",
        "TEMPLATE_AMBIGUOUS",
        "APPROVAL_REJECTED",
        "CANDIDATE_REJECTED",
        "ADMISSION_REJECTED",
        "CANONICAL_PLAN_READY",
    })
    assert len(ADAPTER_STATUSES) == 8


def test_accepted_statuses_are_only_the_two_non_rejecting_outcomes():
    assert ACCEPTED_STATUSES == frozenset({WORKBOOK_ACCEPTED, CANONICAL_PLAN_READY})


@pytest.mark.parametrize("status", sorted(ADAPTER_STATUSES))
def test_default_status_is_a_rejection_not_an_acceptance(status):
    """No status may be assumed: the dataclass default must be a rejection."""
    default = ExcelAdapterResult(None, None, (), None, ())
    assert default.status == WORKBOOK_REJECTED
    assert default.accepted is False
    result = _result(status)
    assert result.status == status


@pytest.mark.parametrize("status", sorted(ADAPTER_STATUSES - ACCEPTED_STATUSES))
def test_rejecting_status_is_never_accepted_even_without_diagnostics(status):
    """Only the two accepted statuses may report acceptance."""
    assert _result(status).accepted is False


@pytest.mark.parametrize("status", sorted(ACCEPTED_STATUSES))
def test_accepted_status_requires_no_diagnostics(status):
    assert _result(status).accepted is True
    assert _result(status, [ExcelAdapterDiagnostic("ANY_CODE")]).accepted is False


def test_canonical_plan_ready_does_not_imply_persistence():
    """The plan-ready outcome is a hand-off, never a write."""
    result = _result(CANONICAL_PLAN_READY)
    assert result.accepted is True
    assert result.admission_plan is None


def test_missing_observation_is_workbook_rejected():
    assert _derive_status(None, None, None, ()) == WORKBOOK_REJECTED


def test_reader_diagnostics_make_workbook_rejected():
    observation = _observation(diagnostics=[ExcelAdapterDiagnostic("WORKSHEET_EMPTY")])
    assert _derive_status(observation, None, None, ()) == WORKBOOK_REJECTED


def test_unresolvable_template_is_template_not_found():
    observation = _observation()
    diagnostics = (ExcelAdapterDiagnostic("TEMPLATE_NOT_FOUND"),)
    assert _derive_status(observation, None, None, diagnostics) == TEMPLATE_NOT_FOUND


def test_ambiguous_template_is_template_ambiguous():
    observation = _observation()
    for code in ("TEMPLATE_AMBIGUOUS", "AMBIGUOUS_TABLE_ANCHOR", "WORKSHEET_IDENTITY_MISMATCH"):
        diagnostics = (ExcelAdapterDiagnostic(code),)
        assert _derive_status(observation, None, None, diagnostics) == TEMPLATE_AMBIGUOUS


def test_rejected_match_is_a_template_outcome_not_a_candidate_outcome():
    observation = _observation()
    diagnostics = (ExcelAdapterDiagnostic("TEMPLATE_NOT_APPROVED"),)
    derived = _derive_status(observation, _match("REJECTED"), None, diagnostics)
    assert derived in {TEMPLATE_NOT_FOUND, TEMPLATE_AMBIGUOUS}
    assert derived != CANDIDATE_REJECTED


def test_candidate_diagnostics_are_candidate_rejected():
    observation = _observation()
    diagnostics = (ExcelAdapterDiagnostic("IN_SCOPE_SELECTION_MISSING", "B2"),)
    assert _derive_status(observation, _match("MATCHED"), None, diagnostics) == CANDIDATE_REJECTED


def test_matched_without_plan_or_diagnostics_is_workbook_accepted():
    assert _derive_status(_observation(), _match("MATCHED"), None, ()) == WORKBOOK_ACCEPTED


def test_plan_presence_is_canonical_plan_ready():
    assert _derive_status(_observation(), _match("MATCHED"), object(), ()) == CANONICAL_PLAN_READY


def test_approval_and_admission_rejections_are_explicit_overrides():
    """Approval and admission failures share candidate-like codes; the stage wins."""
    for status in (APPROVAL_REJECTED, ADMISSION_REJECTED):
        result = _result(status, [ExcelAdapterDiagnostic("APPROVAL_MISSING")])
        assert result.status == status
        assert result.accepted is False


def test_unknown_status_is_rejected_at_construction():
    from src.ingestion.excel.adapter import _result as build

    with pytest.raises(ValueError):
        build(None, None, (), None, (), None, status="SOMETHING_ELSE")
