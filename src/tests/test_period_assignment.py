from __future__ import annotations

import pytest

from src.ingestion.excel.canonical_input import CanonicalInputSpec, DurationBasis, JalaliPeriod, TemporalType
from src.ingestion.excel.period_assignment import (
    PeriodAssignmentError,
    PeriodAssignmentGroup,
    PeriodAssignmentOrigin,
    apply_period_assignment_groups,
    resolve_period_assignment_groups,
)


def _period(year: int, end_month: int, end_day: int = 31) -> JalaliPeriod:
    return JalaliPeriod(
        temporal_type=TemporalType.DURATION,
        start=(year, 1, 1),
        end=(year, end_month, end_day),
        duration_basis=DurationBasis.YTD,
    )


def _spec(period: JalaliPeriod | None = None) -> CanonicalInputSpec:
    return CanonicalInputSpec(
        company=None, report_type=None, report_version=None, metric=None,
        source_unit=None, source_currency=None, source_scale=None, period=period,
    )


def _group(group_id: str, coordinates: tuple[str, ...], period: JalaliPeriod | None = None) -> PeriodAssignmentGroup:
    return PeriodAssignmentGroup(
        group_id=group_id,
        coordinates=coordinates,
        period=period or _period(1403, 6),
        origin=PeriodAssignmentOrigin.OWNER_APPROVED_CONTRACT,
        evidence_refs=("DB-ING-012:CURRENT_1403_6M",),
    )


def test_period_groups_expand_to_exact_coordinate_assignments() -> None:
    result = resolve_period_assignment_groups(
        (_group("current", ("B13", "D13")),),
        required_coordinates=("B13", "D13"),
    )
    assert tuple(item.coordinate for item in result) == ("B13", "D13")
    assert all(item.period == _period(1403, 6) for item in result)


def test_period_groups_preserve_distinct_current_and_comparative_periods() -> None:
    result = resolve_period_assignment_groups(
        (
            _group("current", ("B13",), _period(1403, 6)),
            _group("comparative", ("C13",), _period(1402, 6)),
        ),
        required_coordinates=("B13", "C13"),
    )
    assert result[0].period == _period(1403, 6)
    assert result[1].period == _period(1402, 6)


def test_period_group_assignment_must_cover_every_required_coordinate() -> None:
    with pytest.raises(PeriodAssignmentError) as exc:
        resolve_period_assignment_groups(
            (_group("current", ("B13",)),),
            required_coordinates=("B13", "C13"),
        )
    assert exc.value.code == "PERIOD_ASSIGNMENT_INCOMPLETE"


def test_period_group_assignment_rejects_overlapping_groups() -> None:
    with pytest.raises(PeriodAssignmentError) as exc:
        resolve_period_assignment_groups(
            (_group("one", ("B13",)), _group("two", ("B13",))),
            required_coordinates=("B13",),
        )
    assert exc.value.code == "PERIOD_ASSIGNMENT_OVERLAP"


def test_period_group_assignment_rejects_coordinates_outside_owned_scope() -> None:
    with pytest.raises(PeriodAssignmentError) as exc:
        resolve_period_assignment_groups(
            (_group("current", ("B14",)),),
            required_coordinates=("B13",),
        )
    assert exc.value.code == "PERIOD_ASSIGNMENT_OUTSIDE_SCOPE"


def test_period_group_assignment_rejects_noncanonical_coordinate() -> None:
    with pytest.raises(PeriodAssignmentError) as exc:
        resolve_period_assignment_groups(
            (_group("current", ("b13",)),),
            required_coordinates=("B13",),
        )
    assert exc.value.code == "PERIOD_ASSIGNMENT_COORDINATE_INVALID"


def test_period_group_requires_evidence_reference() -> None:
    group = PeriodAssignmentGroup(
        group_id="current", coordinates=("B13",), period=_period(1403, 6),
        origin=PeriodAssignmentOrigin.OWNER_APPROVED_CONTRACT, evidence_refs=(),
    )
    with pytest.raises(PeriodAssignmentError) as exc:
        resolve_period_assignment_groups((group,), required_coordinates=("B13",))
    assert exc.value.code == "PERIOD_GROUP_EVIDENCE_MISSING"


def test_period_group_rejects_duplicate_group_id() -> None:
    with pytest.raises(PeriodAssignmentError) as exc:
        resolve_period_assignment_groups(
            (_group("same", ("B13",)), _group("same", ("C13",))),
            required_coordinates=("B13", "C13"),
        )
    assert exc.value.code == "PERIOD_GROUP_ID_DUPLICATE"


def test_period_assignments_apply_without_overwriting_semantic_selections() -> None:
    result = apply_period_assignment_groups(
        {"B13": _spec(), "C13": _spec()},
        (
            _group("current", ("B13",), _period(1403, 6)),
            _group("comparative", ("C13",), _period(1402, 6)),
        ),
    )
    assert result["B13"].period == _period(1403, 6)
    assert result["C13"].period == _period(1402, 6)


def test_period_assignments_do_not_overwrite_existing_periods() -> None:
    with pytest.raises(PeriodAssignmentError) as exc:
        apply_period_assignment_groups(
            {"B13": _spec(_period(1403, 6))},
            (_group("current", ("B13",)),),
        )
    assert exc.value.code == "PERIOD_ALREADY_ASSIGNED"
