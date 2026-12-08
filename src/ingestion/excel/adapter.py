"""Fail-closed adapter from an XLSX source to canonical candidate submissions.

The adapter connects the existing reader, approved-template matcher, candidate
builder, and optional admission boundary. It performs no persistence or logging.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from openpyxl.utils.cell import coordinate_to_tuple, get_column_letter, range_boundaries

from src.ingestion.common.sha256 import is_sha256, normalize_sha256
from src.ingestion.canonical_admission import (
    AdmissionRejected,
    CandidateSubmission,
    CanonicalPersistencePlan,
    RevisionContext,
    build_candidate_submission,
    prepare_canonical_batch,
)
from src.ingestion.excel.canonical_input import (
    ApprovedSelection,
    CanonicalInputSpec,
    CandidateValidationError,
)
from src.ingestion.excel.deterministic_matcher import TemplateMatchResult, match_template
from src.ingestion.excel.period_assignment import (
    PeriodAssignment,
    PeriodAssignmentError,
    PeriodAssignmentGroup,
    apply_period_assignment_groups,
    resolve_period_assignment_groups,
)
from src.ingestion.excel.template_catalog import (
    TemplateResolutionError,
)
from src.ingestion.excel.dto import WorkbookObservation
from src.ingestion.excel.reader import (
    BytesSource,
    ExcelReaderConfig,
    ExcelSourceContractError,
    ExcelSourceReadError,
    PathSource,
    read_excel_source,
)


@dataclass(frozen=True, slots=True)
class ExcelAdapterDiagnostic:
    code: str
    coordinate: str | None = None
    worksheet_ordinal: int | None = None
    identity: tuple[str, ...] = ()


WORKBOOK_ACCEPTED = "WORKBOOK_ACCEPTED"
WORKBOOK_REJECTED = "WORKBOOK_REJECTED"
TEMPLATE_NOT_FOUND = "TEMPLATE_NOT_FOUND"
TEMPLATE_AMBIGUOUS = "TEMPLATE_AMBIGUOUS"
APPROVAL_REJECTED = "APPROVAL_REJECTED"
CANDIDATE_REJECTED = "CANDIDATE_REJECTED"
ADMISSION_REJECTED = "ADMISSION_REJECTED"
CANONICAL_PLAN_READY = "CANONICAL_PLAN_READY"

#: The complete, closed set of adapter outcomes. None of them implies that any
#: row was persisted; persistence is owned by the writer, never by the adapter.
ADAPTER_STATUSES = frozenset({
    WORKBOOK_ACCEPTED,
    WORKBOOK_REJECTED,
    TEMPLATE_NOT_FOUND,
    TEMPLATE_AMBIGUOUS,
    APPROVAL_REJECTED,
    CANDIDATE_REJECTED,
    ADMISSION_REJECTED,
    CANONICAL_PLAN_READY,
})

#: Statuses that mean the adapter produced no diagnostics of its own.
ACCEPTED_STATUSES = frozenset({WORKBOOK_ACCEPTED, CANONICAL_PLAN_READY})

#: Matcher diagnostics that mean the template could not be identified
#: uniquely rather than simply being absent or invalid.
_AMBIGUOUS_MATCH_CODES = frozenset({
    "TEMPLATE_AMBIGUOUS",
    "AMBIGUOUS_TABLE_ANCHOR",
    "WORKSHEET_IDENTITY_MISMATCH",
})


@dataclass(frozen=True, slots=True)
class ExcelAdapterResult:
    observation: WorkbookObservation | None
    match: TemplateMatchResult | None
    submissions: tuple[CandidateSubmission, ...]
    admission_plan: CanonicalPersistencePlan | None
    diagnostics: tuple[ExcelAdapterDiagnostic, ...]
    template_version_id: int | None = None
    status: str = WORKBOOK_REJECTED
    period_assignments: tuple[PeriodAssignment, ...] = ()

    @property
    def accepted(self) -> bool:
        return self.status in ACCEPTED_STATUSES and not self.diagnostics


def adapt_excel_source(
    source: BytesSource | PathSource,
    *,
    template_repository: object,
    template_session: object,
    company_id: str,
    report_type_id: str,
    selections_by_coordinate: Mapping[str, CanonicalInputSpec],
    period_assignment_groups: tuple[PeriodAssignmentGroup, ...] | None = None,
    zero_fallback_rules_by_coordinate: Mapping[str, ApprovedSelection] | None = None,
    other_metric_approvals_by_coordinate: Mapping[str, ApprovedSelection] | None = None,
    expected_source_sha256: str | None = None,
    admit: bool = False,
    revision: RevisionContext | None = None,
    reader_config: ExcelReaderConfig | None = None,
    approval_validator: Callable[[CanonicalPersistencePlan], None] | None = None,
) -> ExcelAdapterResult:
    """Read, match, and build explicitly selected submissions; optionally admit.

    ``selections_by_coordinate`` contains per-coordinate semantic selections.
    Without period groups, each spec must already contain its explicit period.
    When ``period_assignment_groups`` is supplied, specs must be period-free;
    the adapter derives required coordinates from the matched Template's owned
    observed cells, expands the groups, and retains the resulting evidence in
    ``ExcelAdapterResult.period_assignments``. Period-mapping approvals remain
    per-coordinate and unchanged; catalog validation remains the responsibility
    of the caller-supplied ``approval_validator`` during admission.
    Admission is only invoked when ``admit`` is exactly ``True`` and an
    explicit revision is supplied. Diagnostics contain codes and source
    coordinates, never cell values or complete financial payloads.
    """
    diagnostics: list[ExcelAdapterDiagnostic] = []
    template_version_id: int | None = None
    period_assignments: tuple[PeriodAssignment, ...] = ()
    if not isinstance(source, (str, Path, bytes, bytearray, memoryview)):
        diagnostics.append(ExcelAdapterDiagnostic("SOURCE_INPUT_INVALID"))
        return _result(None, None, (), None, diagnostics)
    try:
        observation = read_excel_source(source, config=reader_config)
    except ExcelSourceContractError as exc:
        observation = exc.observation
        diagnostics.extend(
            ExcelAdapterDiagnostic(
                item.code,
                item.cell_ref.coordinate if item.cell_ref is not None else None,
                item.worksheet_ordinal or (item.cell_ref.worksheet_ordinal if item.cell_ref is not None else None),
            )
            for item in observation.diagnostics
        )
        return _result(observation, None, (), None, diagnostics)
    except ExcelSourceReadError as exc:
        diagnostics.append(ExcelAdapterDiagnostic(exc.code))
        return _result(None, None, (), None, diagnostics)

    try:
        if getattr(template_repository, "session", None) is not template_session:
            raise TemplateResolutionError("TEMPLATE_REPOSITORY_SESSION_MISMATCH")
        persistent_version, active_template = template_repository.resolve(
            company_external_id=company_id, report_type_id=report_type_id
        )
        template_version_id = persistent_version.template_version_id
    except TemplateResolutionError as exc:
        diagnostics.append(ExcelAdapterDiagnostic(exc.code))
        return _result(observation, None, (), None, diagnostics)
    if not isinstance(selections_by_coordinate, Mapping):
        diagnostics.append(ExcelAdapterDiagnostic("SELECTIONS_INVALID"))
        return _result(observation, None, (), None, diagnostics)
    if period_assignment_groups is not None and (
        not isinstance(period_assignment_groups, tuple)
        or any(not isinstance(group, PeriodAssignmentGroup) for group in period_assignment_groups)
    ):
        diagnostics.append(ExcelAdapterDiagnostic("PERIOD_GROUPS_INVALID"))
        return _result(observation, None, (), None, diagnostics)
    if admit is not True and admit is not False:
        diagnostics.append(ExcelAdapterDiagnostic("ADMISSION_FLAG_INVALID"))
        return _result(observation, None, (), None, diagnostics)
    if expected_source_sha256 is not None:
        if not is_sha256(expected_source_sha256):
            diagnostics.append(ExcelAdapterDiagnostic("EXPECTED_SOURCE_HASH_INVALID"))
            return _result(observation, None, (), None, diagnostics)
        if normalize_sha256(expected_source_sha256) != normalize_sha256(observation.source.sha256):
            diagnostics.append(ExcelAdapterDiagnostic("SOURCE_HASH_MISMATCH"))
            return _result(observation, None, (), None, diagnostics)

    try:
        match = match_template(active_template, observation)
    except (AttributeError, TypeError, ValueError):
        diagnostics.append(ExcelAdapterDiagnostic("TEMPLATE_MATCH_INPUT_INVALID"))
        return _result(observation, None, (), None, diagnostics)
    if match.status != "MATCHED":
        diagnostics.extend(
            ExcelAdapterDiagnostic(item.code, item.coordinate)
            for item in match.diagnostics
        )
        return _result(observation, match, (), None, diagnostics)
    if normalize_sha256(match.source_workbook_sha256) != normalize_sha256(observation.source.sha256):
        diagnostics.append(ExcelAdapterDiagnostic("MATCH_SOURCE_HASH_MISMATCH"))
        return _result(observation, match, (), None, diagnostics)

    specs: dict[str, CanonicalInputSpec] = {}
    for raw_coordinate, spec in selections_by_coordinate.items():
        coordinate = _normalize_coordinate(raw_coordinate)
        if coordinate is None:
            diagnostics.append(ExcelAdapterDiagnostic("SELECTION_COORDINATE_INVALID", str(raw_coordinate)))
            continue
        if coordinate in specs:
            diagnostics.append(ExcelAdapterDiagnostic("SELECTION_COORDINATE_DUPLICATE", coordinate))
            continue
        if not isinstance(spec, CanonicalInputSpec):
            diagnostics.append(ExcelAdapterDiagnostic("SEMANTIC_SELECTION_INVALID", coordinate))
            continue
        if (
            not isinstance(spec.company, ApprovedSelection)
            or not isinstance(spec.report_type, ApprovedSelection)
        ):
            diagnostics.append(ExcelAdapterDiagnostic("SEMANTIC_SELECTION_INVALID", coordinate))
            continue
        if (
            spec.company.identity != company_id
            or spec.report_type.identity != report_type_id
        ):
            diagnostics.append(ExcelAdapterDiagnostic("TEMPLATE_SCOPE_SELECTION_MISMATCH", coordinate))
            continue
        specs[coordinate] = spec

    fallback_rules: dict[str, ApprovedSelection] = {}
    rules_input = {} if zero_fallback_rules_by_coordinate is None else zero_fallback_rules_by_coordinate
    if not isinstance(rules_input, Mapping):
        diagnostics.append(ExcelAdapterDiagnostic("ZERO_FALLBACK_RULES_INVALID"))
    else:
        for raw_coordinate, rule in rules_input.items():
            coordinate = _normalize_coordinate(raw_coordinate)
            if coordinate is None:
                diagnostics.append(ExcelAdapterDiagnostic("FALLBACK_COORDINATE_INVALID", str(raw_coordinate)))
            elif coordinate in fallback_rules:
                diagnostics.append(ExcelAdapterDiagnostic("FALLBACK_COORDINATE_DUPLICATE", coordinate))
            elif not isinstance(rule, ApprovedSelection):
                diagnostics.append(ExcelAdapterDiagnostic("ZERO_FALLBACK_RULE_INVALID", coordinate))
            else:
                fallback_rules[coordinate] = rule

    other_approvals: dict[str, ApprovedSelection] = {}
    other_input = {} if other_metric_approvals_by_coordinate is None else other_metric_approvals_by_coordinate
    if not isinstance(other_input, Mapping):
        diagnostics.append(ExcelAdapterDiagnostic("OTHER_METRIC_APPROVALS_INVALID"))
    else:
        for raw_coordinate, approval in other_input.items():
            coordinate = _normalize_coordinate(raw_coordinate)
            if coordinate is None:
                diagnostics.append(ExcelAdapterDiagnostic("OTHER_APPROVAL_COORDINATE_INVALID", str(raw_coordinate)))
            elif coordinate in other_approvals:
                diagnostics.append(ExcelAdapterDiagnostic("OTHER_APPROVAL_COORDINATE_DUPLICATE", coordinate))
            elif not isinstance(approval, ApprovedSelection):
                diagnostics.append(ExcelAdapterDiagnostic("OTHER_METRIC_APPROVAL_INVALID", coordinate))
            else:
                other_approvals[coordinate] = approval

    owners_by_coordinate: dict[str, tuple[str, ...]] = {}
    for cell in observation.cells:
        if cell.cell_ref.worksheet_ordinal != match.worksheet_ordinal:
            continue
        coordinate = cell.cell_ref.coordinate
        owners = tuple(sorted(
            owner for owner, bounds in match.owned_coordinate_map
            if _coordinate_in_range(coordinate, bounds)
        ))
        if len(owners) > 1:
            diagnostics.append(ExcelAdapterDiagnostic("EXTRACTION_OWNERSHIP_AMBIGUOUS", coordinate))
        elif owners:
            owners_by_coordinate[coordinate] = owners
            if coordinate not in specs:
                diagnostics.append(ExcelAdapterDiagnostic("IN_SCOPE_SELECTION_MISSING", coordinate))

    for coordinate in specs:
        if coordinate not in owners_by_coordinate:
            diagnostics.append(ExcelAdapterDiagnostic("SELECTION_OUTSIDE_OWNED_RANGE", coordinate))

    if period_assignment_groups is not None and not diagnostics:
        required_coordinates = tuple(sorted(owners_by_coordinate))
        try:
            period_assignments = resolve_period_assignment_groups(
                period_assignment_groups,
                required_coordinates=required_coordinates,
            )
            specs = apply_period_assignment_groups(
                specs,
                period_assignment_groups,
                required_coordinates=required_coordinates,
            )
        except PeriodAssignmentError as exc:
            period_assignments = ()
            diagnostics.append(ExcelAdapterDiagnostic(exc.code))

    for coordinate in fallback_rules:
        if coordinate not in specs:
            diagnostics.append(ExcelAdapterDiagnostic("FALLBACK_SELECTION_MISSING", coordinate))
    for coordinate in other_approvals:
        if coordinate not in specs:
            diagnostics.append(ExcelAdapterDiagnostic("OTHER_APPROVAL_SELECTION_MISSING", coordinate))

    submissions: list[CandidateSubmission] = []
    for coordinate in sorted(specs):
        if coordinate not in owners_by_coordinate:
            continue
        try:
            submissions.append(build_candidate_submission(
                observation,
                match,
                coordinate=coordinate,
                spec=specs[coordinate],
                zero_fallback_rule=fallback_rules.get(coordinate),
                other_metric_approval=other_approvals.get(coordinate),
            ))
        except CandidateValidationError as exc:
            diagnostics.append(ExcelAdapterDiagnostic(exc.code, coordinate))
        except (AttributeError, TypeError, ValueError):
            diagnostics.append(ExcelAdapterDiagnostic("CANDIDATE_BUILD_INPUT_INVALID", coordinate))

    if not submissions and not diagnostics:
        diagnostics.append(ExcelAdapterDiagnostic("CANDIDATES_EMPTY"))
    if diagnostics:
        return _result(
            observation, match, (), None, diagnostics,
            period_assignments=period_assignments,
        )

    if admit:
        if revision is None:
            diagnostics.append(ExcelAdapterDiagnostic("REVISION_CONTEXT_REQUIRED"))
            return _result(
                observation, match, (), None, diagnostics, status=ADMISSION_REJECTED,
                period_assignments=period_assignments,
            )
        try:
            plan = prepare_canonical_batch(tuple(submissions), revision=revision)
        except AdmissionRejected as exc:
            diagnostics.extend(
                ExcelAdapterDiagnostic(item.code.value, identity=item.identity)
                for item in exc.diagnostics
            )
            return _result(
                observation, match, (), None, diagnostics, status=ADMISSION_REJECTED,
                period_assignments=period_assignments,
            )
        if approval_validator is not None:
            try:
                approval_validator(plan)
            except Exception as exc:
                code = getattr(exc, "code", "APPROVAL_CATALOG_VALIDATION_FAILED")
                diagnostics.append(ExcelAdapterDiagnostic(str(code)))
                return _result(
                    observation,
                    match,
                    (),
                    None,
                    diagnostics,
                    status=APPROVAL_REJECTED,
                    period_assignments=period_assignments,
                )
        return _result(
            observation,
            match,
            tuple(submissions),
            plan,
            (),
            template_version_id,
            status=CANONICAL_PLAN_READY,
            period_assignments=period_assignments,
        )

    return _result(
        observation,
        match,
        tuple(submissions),
        None,
        (),
        template_version_id,
        status=WORKBOOK_ACCEPTED,
        period_assignments=period_assignments,
    )


def _normalize_coordinate(value: object) -> str | None:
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


def _coordinate_in_range(coordinate: str, bounds: str) -> bool:
    try:
        row, column = coordinate_to_tuple(coordinate)
        left, top, right, bottom = range_boundaries(bounds)
        return left <= column <= right and top <= row <= bottom
    except (TypeError, ValueError):
        return False


def _result(
    observation: WorkbookObservation | None,
    match: TemplateMatchResult | None,
    submissions: tuple[CandidateSubmission, ...],
    plan: CanonicalPersistencePlan | None,
    diagnostics: list[ExcelAdapterDiagnostic] | tuple[ExcelAdapterDiagnostic, ...],
    template_version_id: int | None = None,
    *,
    status: str | None = None,
    period_assignments: tuple[PeriodAssignment, ...] = (),
) -> ExcelAdapterResult:
    unique = set(diagnostics)
    ordered = tuple(sorted(
        unique,
        key=lambda item: (
            item.code,
            item.worksheet_ordinal or 0,
            item.coordinate or "",
            item.identity,
        ),
    ))
    resolved = status if status is not None else _derive_status(
        observation, match, plan, ordered
    )
    if resolved not in ADAPTER_STATUSES:
        raise ValueError(f"Unknown adapter status: {resolved!r}")
    return ExcelAdapterResult(
        observation, match, submissions, plan, ordered, template_version_id, resolved,
        period_assignments,
    )


def _derive_status(
    observation: WorkbookObservation | None,
    match: TemplateMatchResult | None,
    plan: CanonicalPersistencePlan | None,
    diagnostics: tuple[ExcelAdapterDiagnostic, ...],
) -> str:
    """Derive the single explicit outcome for results without a stage override.

    Only the approval and admission stages need an override, because their
    diagnostics are indistinguishable from candidate diagnostics by code alone.
    """
    if observation is None or observation.diagnostics:
        return WORKBOOK_REJECTED
    if match is None or match.status != "MATCHED":
        codes = {item.code for item in diagnostics}
        if codes & _AMBIGUOUS_MATCH_CODES:
            return TEMPLATE_AMBIGUOUS
        return TEMPLATE_NOT_FOUND
    if plan is not None:
        return CANONICAL_PLAN_READY
    if diagnostics:
        return CANDIDATE_REJECTED
    return WORKBOOK_ACCEPTED
