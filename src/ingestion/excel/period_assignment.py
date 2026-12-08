"""Explicit, transient assignment of reusable reporting periods to Excel coordinates.

This module does not infer periods from workbook headers and does not assign
canonical identities or approvals. Callers supply evidence-backed groups;
the Adapter expands them against the matched Template's owned observed cells.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, replace
from enum import StrEnum

from openpyxl.utils.cell import coordinate_to_tuple, get_column_letter

from src.ingestion.excel.canonical_input import CanonicalInputSpec, JalaliPeriod


class PeriodAssignmentError(ValueError):
    """Stable-code failure while expanding period groups to exact coordinates."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        super().__init__(f"{code}: {message}")


class PeriodAssignmentOrigin(StrEnum):
    SOURCE_HEADER = "SOURCE_HEADER"
    OWNER_APPROVED_CONTRACT = "OWNER_APPROVED_CONTRACT"
    USER_EXPLICIT_SELECTION = "USER_EXPLICIT_SELECTION"


@dataclass(frozen=True, slots=True)
class PeriodAssignmentGroup:
    """One reusable period assigned to an explicit set of source coordinates."""

    group_id: str
    coordinates: tuple[str, ...]
    period: JalaliPeriod
    origin: PeriodAssignmentOrigin
    evidence_refs: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class PeriodAssignment:
    coordinate: str
    group_id: str
    period: JalaliPeriod
    origin: PeriodAssignmentOrigin
    evidence_refs: tuple[str, ...]


def _canonical_coordinate(value: object) -> str | None:
    if not isinstance(value, str):
        return None
    try:
        row, column = coordinate_to_tuple(value)
        if row < 1 or column < 1:
            return None
        normalized = f"{get_column_letter(column)}{row}"
    except (TypeError, ValueError):
        return None
    return normalized if value == normalized else None


def resolve_period_assignment_groups(
    groups: tuple[PeriodAssignmentGroup, ...],
    *,
    required_coordinates: tuple[str, ...],
) -> tuple[PeriodAssignment, ...]:
    """Expand groups and require exactly one evidence-backed assignment per coordinate.

    The required coordinate set should come from the matched Template's owned
    extraction cells. No header parsing, row inference, or fallback is performed.
    """
    if not isinstance(groups, tuple) or any(not isinstance(g, PeriodAssignmentGroup) for g in groups):
        raise PeriodAssignmentError("PERIOD_GROUPS_INVALID", "Period groups must be an immutable tuple of PeriodAssignmentGroup values.")
    if not isinstance(required_coordinates, tuple):
        raise PeriodAssignmentError("PERIOD_REQUIRED_COORDINATES_INVALID", "Required coordinates must be an immutable tuple.")

    required: set[str] = set()
    for raw in required_coordinates:
        coordinate = _canonical_coordinate(raw)
        if coordinate is None:
            raise PeriodAssignmentError("PERIOD_REQUIRED_COORDINATE_INVALID", "Required coordinates must be canonical A1 references.")
        if coordinate in required:
            raise PeriodAssignmentError("PERIOD_REQUIRED_COORDINATE_DUPLICATE", f"Required coordinate {coordinate} is repeated.")
        required.add(coordinate)

    seen_group_ids: set[str] = set()
    assignments: dict[str, PeriodAssignment] = {}
    for group in groups:
        if not isinstance(group.group_id, str) or not group.group_id or group.group_id != group.group_id.strip():
            raise PeriodAssignmentError("PERIOD_GROUP_ID_INVALID", "Each group requires a non-empty, trimmed ID.")
        if group.group_id in seen_group_ids:
            raise PeriodAssignmentError("PERIOD_GROUP_ID_DUPLICATE", f"Group ID {group.group_id} is repeated.")
        seen_group_ids.add(group.group_id)
        if not isinstance(group.coordinates, tuple) or not group.coordinates:
            raise PeriodAssignmentError("PERIOD_GROUP_COORDINATES_INVALID", f"Group {group.group_id} requires a non-empty coordinate tuple.")
        if not isinstance(group.period, JalaliPeriod) or group.period.temporal_type is None or group.period.start is None or group.period.end is None:
            raise PeriodAssignmentError("PERIOD_GROUP_PERIOD_INVALID", f"Group {group.group_id} requires an explicit JalaliPeriod.")
        if not isinstance(group.origin, PeriodAssignmentOrigin):
            raise PeriodAssignmentError("PERIOD_GROUP_ORIGIN_INVALID", f"Group {group.group_id} requires a recognized assignment origin.")
        if (not isinstance(group.evidence_refs, tuple) or not group.evidence_refs
                or any(not isinstance(ref, str) or not ref or ref != ref.strip() for ref in group.evidence_refs)):
            raise PeriodAssignmentError("PERIOD_GROUP_EVIDENCE_MISSING", f"Group {group.group_id} requires non-empty evidence references.")

        local: set[str] = set()
        for raw in group.coordinates:
            coordinate = _canonical_coordinate(raw)
            if coordinate is None:
                raise PeriodAssignmentError("PERIOD_ASSIGNMENT_COORDINATE_INVALID", f"Group {group.group_id} contains a non-canonical A1 coordinate.")
            if coordinate in local:
                raise PeriodAssignmentError("PERIOD_ASSIGNMENT_COORDINATE_DUPLICATE", f"Group {group.group_id} repeats coordinate {coordinate}.")
            local.add(coordinate)
            if coordinate not in required:
                raise PeriodAssignmentError("PERIOD_ASSIGNMENT_OUTSIDE_SCOPE", f"Coordinate {coordinate} is not in the required owned-coordinate set.")
            if coordinate in assignments:
                raise PeriodAssignmentError("PERIOD_ASSIGNMENT_OVERLAP", f"Coordinate {coordinate} is assigned by more than one group.")
            assignments[coordinate] = PeriodAssignment(
                coordinate=coordinate,
                group_id=group.group_id,
                period=group.period,
                origin=group.origin,
                evidence_refs=group.evidence_refs,
            )

    missing = sorted(required - assignments.keys())
    if missing:
        raise PeriodAssignmentError("PERIOD_ASSIGNMENT_INCOMPLETE", f"No period assignment was supplied for: {', '.join(missing)}.")
    return tuple(assignments[key] for key in sorted(assignments))


def apply_period_assignment_groups(
    base_selections: Mapping[str, CanonicalInputSpec],
    groups: tuple[PeriodAssignmentGroup, ...],
    *,
    required_coordinates: tuple[str, ...] | None = None,
) -> dict[str, CanonicalInputSpec]:
    """Attach explicit period groups to period-free semantic selections.

    Semantic/metric/unit selections remain per-coordinate. This helper only
    supplies the temporal field and leaves approval validation to Candidate.
    """
    if not isinstance(base_selections, Mapping):
        raise PeriodAssignmentError("PERIOD_BASE_SELECTIONS_INVALID", "Base selections must be a coordinate-to-spec mapping.")

    normalized: dict[str, CanonicalInputSpec] = {}
    for raw, spec in base_selections.items():
        coordinate = _canonical_coordinate(raw)
        if coordinate is None:
            raise PeriodAssignmentError("PERIOD_BASE_COORDINATE_INVALID", "Base selection keys must be canonical A1 references.")
        if coordinate in normalized:
            raise PeriodAssignmentError("PERIOD_BASE_COORDINATE_DUPLICATE", f"Base selection coordinate {coordinate} is repeated.")
        if not isinstance(spec, CanonicalInputSpec):
            raise PeriodAssignmentError("PERIOD_BASE_SELECTION_INVALID", f"Base selection at {coordinate} is not CanonicalInputSpec.")
        if spec.period is not None:
            raise PeriodAssignmentError("PERIOD_ALREADY_ASSIGNED", f"Base selection at {coordinate} already contains a period.")
        normalized[coordinate] = spec

    required = tuple(sorted(normalized)) if required_coordinates is None else required_coordinates
    assignments = resolve_period_assignment_groups(
        groups,
        required_coordinates=required,
    )
    required_set = set(required)
    if set(normalized) != required_set:
        raise PeriodAssignmentError(
            "PERIOD_BASE_SELECTION_SCOPE_MISMATCH",
            "Base semantic selections must cover exactly the required owned coordinates.",
        )
    periods = {item.coordinate: item.period for item in assignments}
    return {coordinate: replace(spec, period=periods[coordinate]) for coordinate, spec in normalized.items()}
