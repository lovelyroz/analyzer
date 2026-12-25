"""Jalali-native point-in-time reads for canonical BANK financial facts."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Iterable

from sqlalchemy import and_, select
from sqlalchemy.orm import Session

from src.core.jalali import (
    is_valid_jalali_components, jalali_date_at_utc_cutoff,
    validate_jalali_date,
)
from src.models.canonical import (
    CanonicalDimensionMember, CanonicalFactProvenance,
    CanonicalFinancialFact, CanonicalFinancialPeriod, CanonicalReport,
    CanonicalReportVersion,
)
from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle


@dataclass(frozen=True, slots=True)
class CanonicalFactAtCutoff:
    company_id: int
    report_type_id: str
    metric_id: int
    period_id: int
    temporal_type: str
    start_jalali: tuple[int, int, int]
    end_jalali: tuple[int, int, int]
    duration_basis: str | None
    value_integer: int | None
    value_state: str
    scenario: str
    source_unit: str
    source_currency: str
    source_scale: str
    report_version_id: int
    publication_datetime: datetime
    is_audited: bool
    is_restated: bool
    dimensions: tuple[tuple[str, str], ...]
    source_identity: str
    revision_identity: str
    source_coordinate: str
    value_origin: str = "SOURCE_REPORTED"
    value_conversion_policy: str | None = None


@dataclass(frozen=True, slots=True)
class CanonicalStandaloneQuarter:
    company_id: int
    report_type_id: str
    metric_id: int
    scenario: str
    quarter_number: int
    period_start_jalali: tuple[int, int, int]
    period_end_jalali: tuple[int, int, int]
    value_integer: int
    source_report_version_ids: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class CanonicalShareObservationAtCutoff:
    share_observation_id: int
    company_id: int
    shares_outstanding: int
    effective_jalali: tuple[int, int, int]
    recorded_at_utc: datetime
    supersedes_observation_id: int | None
    voided: bool = False


@dataclass(frozen=True, slots=True)
class CanonicalShareHistoryAtCutoff:
    company_id: int
    software_use_start_jalali: tuple[int, int, int]
    cutoff_jalali: tuple[int, int, int]
    observations: tuple[CanonicalShareObservationAtCutoff, ...]


class CanonicalShareReadError(ValueError):
    """Fail-closed error for invalid canonical manual share history."""

    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


def load_canonical_share_history(
    session: Session,
    company_id: int,
    *,
    cutoff: datetime,
) -> CanonicalShareHistoryAtCutoff:
    """Resolve manual share observations visible and effective at ``cutoff``.

    The cutoff must be aware. SQLite's naive ``CURRENT_TIMESTAMP`` values are
    interpreted as UTC, matching the existing canonical publication-time
    comparison convention.
    """
    if type(company_id) is not int or company_id <= 0:
        raise CanonicalShareReadError("CANONICAL_SHARE_COMPANY_INVALID")
    if (not isinstance(cutoff, datetime) or cutoff.tzinfo is None
            or cutoff.utcoffset() is None):
        raise CanonicalShareReadError("CANONICAL_SHARE_CUTOFF_INVALID")
    try:
        cutoff_jalali = jalali_date_at_utc_cutoff(cutoff)
        start_row = session.get(CompanySoftwareLifecycle, company_id)
        if start_row is None:
            raise CanonicalShareReadError("CANONICAL_SHARE_USE_START_MISSING")
        start = validate_jalali_date((
            start_row.software_use_start_jalali_year,
            start_row.software_use_start_jalali_month,
            start_row.software_use_start_jalali_day,
        ), label="software_use_start_jalali")
    except CanonicalShareReadError:
        raise
    except RuntimeError as exc:
        raise CanonicalShareReadError("CANONICAL_SHARE_TIMEZONE_DATA_MISSING") from exc
    except (TypeError, ValueError, OverflowError) as exc:
        raise CanonicalShareReadError("CANONICAL_SHARE_DATE_INVALID") from exc

    if not is_valid_jalali_components(*cutoff_jalali):
        raise CanonicalShareReadError("CANONICAL_SHARE_CUTOFF_INVALID")
    cutoff_utc = cutoff.astimezone(timezone.utc)
    rows = session.scalars(select(CanonicalShareObservation).where(
        CanonicalShareObservation.company_id == company_id,
        CanonicalShareObservation.recorded_at <= cutoff_utc.replace(tzinfo=None),
    ).order_by(CanonicalShareObservation.share_observation_id)).all()

    visible: dict[int, CanonicalShareObservationAtCutoff] = {}
    for row in rows:
        try:
            effective = validate_jalali_date((
                row.effective_jalali_year, row.effective_jalali_month,
                row.effective_jalali_day,
            ), label="share_effective_jalali")
        except (TypeError, ValueError, OverflowError) as exc:
            raise CanonicalShareReadError("CANONICAL_SHARE_DATE_INVALID") from exc
        if (type(row.shares_outstanding) is not int or row.shares_outstanding < 0
                or row.recorded_at is None):
            raise CanonicalShareReadError("CANONICAL_SHARE_OBSERVATION_INVALID")
        if row.voided_at is not None and (
            row.voided_by is None or not row.voided_by.strip()
            or row.void_reason is None or not row.void_reason.strip()
        ):
            raise CanonicalShareReadError("CANONICAL_SHARE_VOID_AUDIT_INVALID")
        if effective < start:
            raise CanonicalShareReadError("CANONICAL_SHARE_OUTSIDE_USE_START")
        # A future-effective value is neither part of today's series nor a
        # superseding correction for today's resolved history.
        if effective > cutoff_jalali:
            continue
        recorded = row.recorded_at
        if recorded.tzinfo is None:
            recorded = recorded.replace(tzinfo=timezone.utc)
        else:
            recorded = recorded.astimezone(timezone.utc)
        visible[row.share_observation_id] = CanonicalShareObservationAtCutoff(
            share_observation_id=row.share_observation_id,
            company_id=row.company_id,
            shares_outstanding=row.shares_outstanding,
            effective_jalali=effective,
            recorded_at_utc=recorded,
            supersedes_observation_id=row.supersedes_observation_id,
            voided=(
                row.voided_at is not None
                and (row.voided_at.replace(tzinfo=timezone.utc)
                     if row.voided_at.tzinfo is None else row.voided_at.astimezone(timezone.utc))
                <= cutoff_utc
            ),
        )

    children: dict[int, list[int]] = {}
    for observation in visible.values():
        parent_id = observation.supersedes_observation_id
        if parent_id is None:
            continue
        parent = visible.get(parent_id)
        if (parent is None or parent.company_id != observation.company_id
                or parent.effective_jalali != observation.effective_jalali):
            raise CanonicalShareReadError("CANONICAL_SHARE_SUPERSESSION_INVALID")
        children.setdefault(parent_id, []).append(observation.share_observation_id)

    by_date: dict[tuple[int, int, int], list[CanonicalShareObservationAtCutoff]] = {}
    for observation in visible.values():
        by_date.setdefault(observation.effective_jalali, []).append(observation)
    resolved: list[CanonicalShareObservationAtCutoff] = []
    for effective, dated in by_date.items():
        roots = [row for row in dated if row.supersedes_observation_id is None]
        leaves = [row for row in dated if not children.get(row.share_observation_id)]
        active_leaves = [row for row in leaves if not row.voided]
        if len(roots) != 1 or len(leaves) != 1 or len(active_leaves) > 1:
            raise CanonicalShareReadError("CANONICAL_SHARE_CORRECTION_CHAIN_INVALID")
        if not active_leaves:
            # A voided terminal observation removes this effective date from
            # the active share series without erasing its audit lineage.
            continue
        visited: set[int] = set()
        current = active_leaves[0]
        while True:
            if current.share_observation_id in visited:
                raise CanonicalShareReadError("CANONICAL_SHARE_CORRECTION_CYCLE")
            visited.add(current.share_observation_id)
            if current.supersedes_observation_id is None:
                break
            parent = visible.get(current.supersedes_observation_id)
            if parent is None:
                raise CanonicalShareReadError("CANONICAL_SHARE_SUPERSESSION_INVALID")
            current = parent
        if len(visited) != len(dated):
            raise CanonicalShareReadError("CANONICAL_SHARE_CORRECTION_CHAIN_INVALID")
        resolved.append(active_leaves[0])

    return CanonicalShareHistoryAtCutoff(
        company_id=company_id,
        software_use_start_jalali=start,
        cutoff_jalali=cutoff_jalali,
        observations=tuple(sorted(resolved, key=lambda item: item.effective_jalali)),
    )


def derive_standalone_quarters(
    facts: Iterable[CanonicalFactAtCutoff],
) -> list[CanonicalStandaloneQuarter]:
    """Derive quarter-only values in memory from compatible BANK YTD facts.

    This is a read-side calculation only. It returns no ORM objects and writes
    no calculated values. Inputs must already have been PIT-filtered by
    ``load_canonical_financial_facts``.
    """
    ytd: dict[tuple[object, ...], dict[int, CanonicalFactAtCutoff]] = {}
    for fact in facts:
        if (fact.report_type_id != "PERIODIC_FINANCIAL" or fact.temporal_type != "DURATION"
                or fact.duration_basis != "YTD" or fact.value_integer is None
                or fact.value_state != "REPORTED_VALUE"):
            continue
        start, end = fact.start_jalali, fact.end_jalali
        if start[2] != 1 or not _is_jalali_month_end(end):
            continue
        months = (end[0] - start[0]) * 12 + end[1] - start[1] + 1
        if months not in {3, 6, 9, 12}:
            continue
        key = (fact.company_id, fact.report_type_id, fact.metric_id, fact.scenario,
               start, fact.dimensions, fact.source_unit, fact.source_currency, fact.source_scale)
        periods = ytd.setdefault(key, {})
        if months in periods:
            # Duplicate period identities make caller-supplied snapshots ambiguous.
            periods[months] = None  # type: ignore[assignment]
        else:
            periods[months] = fact

    result: list[CanonicalStandaloneQuarter] = []
    for key, periods in ytd.items():
        company_id, report_type_id, metric_id, scenario, fiscal_start, *_ = key
        for months in (3, 6, 9, 12):
            current = periods.get(months)
            if current is None:
                continue
            previous = None if months == 3 else periods.get(months - 3)
            if months != 3 and previous is None:
                continue
            value = current.value_integer if previous is None else current.value_integer - previous.value_integer
            quarter_start = fiscal_start if previous is None else _next_jalali_month(previous.end_jalali)
            result.append(CanonicalStandaloneQuarter(
                company_id=company_id, report_type_id=report_type_id, metric_id=metric_id,
                scenario=scenario, quarter_number=months // 3,
                period_start_jalali=quarter_start, period_end_jalali=current.end_jalali,
                value_integer=value,
                source_report_version_ids=((current.report_version_id,) if previous is None else
                                           (previous.report_version_id, current.report_version_id)),
            ))
    return sorted(result, key=lambda item: (item.period_end_jalali, item.metric_id, item.scenario))


def load_canonical_financial_facts(
    session: Session,
    company_id: int,
    *,
    cutoff: datetime,
    metric_ids: tuple[int, ...] | None = None,
    report_type_id: str | None = None,
) -> list[CanonicalFactAtCutoff]:
    """Return the highest-quality visible version per report type/fact identity.

    Period ordering and identity remain Jalali components. Publication time is
    the PIT cutoff; within that set, audited/restated priority precedes
    publication time. Remaining business-priority ties fail closed. A period
    end never substitutes for publication.
    """
    if not isinstance(cutoff, datetime):
        raise CanonicalQueryError("CANONICAL_CUTOFF_INVALID")
    version_scope = [
        CanonicalReport.company_id == company_id,
        CanonicalReportVersion.publication_datetime <= _utc_naive(cutoff),
    ]
    if report_type_id is not None:
        version_scope.append(CanonicalReport.report_type_id == report_type_id)
    visible_versions = session.execute(
        select(CanonicalReportVersion)
        .join(CanonicalReport,
              CanonicalReportVersion.canonical_report_id == CanonicalReport.canonical_report_id)
        .where(and_(*version_scope))
    ).scalars().all()
    if not visible_versions:
        return []
    if any(
        type(version.is_audited) is not bool
        or type(version.is_restated) is not bool
        for version in visible_versions
    ):
        raise CanonicalQueryError("CANONICAL_VERSION_FLAGS_UNKNOWN")

    _validate_visible_supersession_lineage(session, visible_versions)

    versions_by_report: dict[int, list[CanonicalReportVersion]] = {}
    for version in visible_versions:
        versions_by_report.setdefault(version.canonical_report_id, []).append(version)

    selected_version_ids: list[int] = []
    for versions in versions_by_report.values():
        ranked = [
            ((version.is_audited, version.is_restated,
              version.publication_datetime), version)
            for version in versions
        ]
        best_rank = max(rank for rank, _version in ranked)
        best_versions = [version for rank, version in ranked if rank == best_rank]
        if len(best_versions) != 1:
            raise CanonicalQueryError("CANONICAL_VERSION_AMBIGUOUS")
        selected_version_ids.append(best_versions[0].canonical_report_version_id)

    statement = (
        select(CanonicalFinancialFact, CanonicalFinancialPeriod,
               CanonicalReportVersion, CanonicalReport, CanonicalFactProvenance)
        .join(CanonicalReportVersion,
              CanonicalFinancialFact.report_version_id == CanonicalReportVersion.canonical_report_version_id)
        .join(CanonicalReport,
              CanonicalReportVersion.canonical_report_id == CanonicalReport.canonical_report_id)
        .join(CanonicalFinancialPeriod,
              CanonicalFinancialFact.period_id == CanonicalFinancialPeriod.period_id)
        .join(CanonicalFactProvenance,
              CanonicalFactProvenance.fact_id == CanonicalFinancialFact.fact_id)
        .where(and_(CanonicalReport.company_id == company_id,
                    CanonicalReportVersion.canonical_report_version_id.in_(selected_version_ids)))
    )
    if metric_ids is not None:
        if not metric_ids:
            return []
        statement = statement.where(CanonicalFinancialFact.metric_id.in_(metric_ids))
    if report_type_id is not None:
        statement = statement.where(CanonicalReport.report_type_id == report_type_id)
    rows = session.execute(statement).all()
    chosen: dict[
        tuple[object, ...],
        tuple[CanonicalFactAtCutoff, tuple[bool, bool, datetime], int],
    ] = {}
    for fact, period, version, report, provenance in rows:
        if period.company_id != report.company_id:
            raise CanonicalQueryError("CANONICAL_FACT_SCOPE_INVALID")
        if (provenance.source_identity != version.source_identity
                or provenance.revision_identity != version.revision_identity
                or provenance.source_artifact_sha256 != version.source_artifact_sha256):
            raise CanonicalQueryError("CANONICAL_FACT_PROVENANCE_VERSION_MISMATCH")
        dimensions = tuple(sorted(session.execute(
            select(CanonicalDimensionMember.dimension_id,
                   CanonicalDimensionMember.dimension_value_id)
            .where(CanonicalDimensionMember.dimension_set_id == fact.dimension_set_id)
        ).all()))
        dto = CanonicalFactAtCutoff(
            company_id=report.company_id, report_type_id=report.report_type_id,
            metric_id=fact.metric_id,
            period_id=period.period_id, temporal_type=period.temporal_type,
            start_jalali=(period.start_year, period.start_month, period.start_day),
            end_jalali=(period.end_year, period.end_month, period.end_day),
            duration_basis=fact.duration_basis, value_integer=fact.value_integer,
            value_conversion_policy=fact.value_conversion_policy,
            value_state=fact.value_state, value_origin=fact.value_origin,
            source_unit=fact.source_unit,
            scenario=fact.scenario,
            source_currency=fact.source_currency, source_scale=fact.source_scale,
            report_version_id=version.canonical_report_version_id,
            publication_datetime=version.publication_datetime,
            is_audited=version.is_audited, is_restated=version.is_restated,
            dimensions=dimensions, source_identity=provenance.source_identity,
            revision_identity=provenance.revision_identity,
            source_coordinate=provenance.source_coordinate,
        )
        key = (dto.report_type_id, dto.scenario, fact.metric_id,
               dto.start_jalali, dto.end_jalali, dimensions)
        # No owner-approved version-number priority exists. Database IDs and
        # unapproved version numbering must not resolve business-level ties.
        rank = (bool(version.is_audited), bool(version.is_restated),
                version.publication_datetime)
        current = chosen.get(key)
        if current is not None and report.canonical_report_id != current[2]:
            raise CanonicalQueryError("CANONICAL_REPORT_IDENTITY_AMBIGUOUS")
        if current is not None and rank == current[1]:
            raise CanonicalQueryError("CANONICAL_VERSION_AMBIGUOUS")
        if current is None or rank > current[1]:
            chosen[key] = (dto, rank, report.canonical_report_id)
    return sorted((item[0] for item in chosen.values()),
                  key=lambda item: (item.end_jalali, item.start_jalali, item.report_type_id,
                                    item.scenario, item.metric_id, item.dimensions))


class CanonicalQueryError(ValueError):
    """Stable fail-closed error for ambiguous canonical query results."""



def _validate_visible_supersession_lineage(
    session: Session,
    versions: list[CanonicalReportVersion],
) -> None:
    """Validate the complete persisted lineage for every report in the PIT set.

    A future-dated child can still prove that a visible parent has a fork.
    Likewise, a cycle or broken ancestor outside the cutoff remains corrupt
    lineage and must not be hidden by the PIT boundary.
    """
    report_ids = {item.canonical_report_id for item in versions}
    all_versions = session.scalars(select(CanonicalReportVersion).where(
        CanonicalReportVersion.canonical_report_id.in_(report_ids)
    )).all()
    by_id = {item.canonical_report_version_id: item for item in all_versions}
    children: dict[int, list[int]] = {}

    for version in all_versions:
        parent_id = version.supersedes_version_id
        if parent_id is None:
            continue
        parent = by_id.get(parent_id)
        if parent is None or parent.canonical_report_id != version.canonical_report_id:
            raise CanonicalQueryError("CANONICAL_SUPERSESSION_LINEAGE_INVALID")
        children.setdefault(parent_id, []).append(version.canonical_report_version_id)

    if any(len(child_ids) > 1 for child_ids in children.values()):
        raise CanonicalQueryError("CANONICAL_SUPERSESSION_LINEAGE_FORKED")

    completed: set[int] = set()
    for version in all_versions:
        current_id = version.canonical_report_version_id
        path: set[int] = set()
        while current_id not in completed:
            if current_id in path:
                raise CanonicalQueryError("CANONICAL_SUPERSESSION_LINEAGE_CYCLE")
            path.add(current_id)
            current = by_id[current_id]
            parent_id = current.supersedes_version_id
            if parent_id is None:
                break
            current_id = parent_id
        completed.update(path)

    roots_by_report: dict[int, int] = {}
    for version in all_versions:
        if version.supersedes_version_id is None:
            roots_by_report[version.canonical_report_id] = (
                roots_by_report.get(version.canonical_report_id, 0) + 1
            )
    if any(root_count != 1 for root_count in roots_by_report.values()):
        raise CanonicalQueryError("CANONICAL_SUPERSESSION_LINEAGE_DISCONNECTED")

    _validate_complete_version_snapshots(session, all_versions)


def _validate_complete_version_snapshots(
    session: Session,
    versions: list[CanonicalReportVersion],
) -> None:
    """Reject empty, provenance-incomplete, or partial correction snapshots."""
    version_ids = {item.canonical_report_version_id for item in versions}
    if not version_ids:
        return
    rows = session.execute(
        select(
            CanonicalFinancialFact.report_version_id,
            CanonicalFinancialFact.period_id,
            CanonicalFinancialFact.metric_id,
            CanonicalFinancialFact.dimension_set_id,
            CanonicalFinancialPeriod.company_id,
            CanonicalReport.company_id,
            CanonicalFactProvenance.fact_id,
            CanonicalFactProvenance.source_identity,
            CanonicalFactProvenance.revision_identity,
            CanonicalFactProvenance.source_artifact_sha256,
            CanonicalReportVersion.source_identity,
            CanonicalReportVersion.revision_identity,
            CanonicalReportVersion.source_artifact_sha256,
        )
        .join(CanonicalReportVersion,
              CanonicalReportVersion.canonical_report_version_id
              == CanonicalFinancialFact.report_version_id)
        .outerjoin(CanonicalFinancialPeriod,
                   CanonicalFinancialPeriod.period_id == CanonicalFinancialFact.period_id)
        .join(CanonicalReport,
              CanonicalReport.canonical_report_id
              == CanonicalReportVersion.canonical_report_id)
        .outerjoin(CanonicalFactProvenance,
                   CanonicalFactProvenance.fact_id == CanonicalFinancialFact.fact_id)
        .where(CanonicalFinancialFact.report_version_id.in_(version_ids))
    ).all()
    identities_by_version: dict[int, set[tuple[int, int, int]]] = {
        version_id: set() for version_id in version_ids
    }
    for (version_id, period_id, metric_id, dimension_set_id, period_company_id,
         report_company_id, provenance_fact_id,
         provenance_source, provenance_revision, provenance_hash,
         version_source, version_revision, version_hash) in rows:
        if period_company_id is None or period_company_id != report_company_id:
            raise CanonicalQueryError("CANONICAL_FACT_SCOPE_INVALID")
        if provenance_fact_id is None:
            raise CanonicalQueryError("CANONICAL_FACT_PROVENANCE_INCOMPLETE")
        if (provenance_source != version_source
                or provenance_revision != version_revision
                or provenance_hash != version_hash):
            raise CanonicalQueryError("CANONICAL_FACT_PROVENANCE_VERSION_MISMATCH")
        identities_by_version[version_id].add((period_id, metric_id, dimension_set_id))

    by_id = {item.canonical_report_version_id: item for item in versions}
    for version_id, version in by_id.items():
        identities = identities_by_version[version_id]
        if not identities:
            raise CanonicalQueryError("CANONICAL_VERSION_SNAPSHOT_INCOMPLETE")
        if version.supersedes_version_id is not None:
            predecessor_identities = identities_by_version[version.supersedes_version_id]
            if not predecessor_identities.issubset(identities):
                raise CanonicalQueryError("CANONICAL_VERSION_SNAPSHOT_INCOMPLETE")


def _utc_naive(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value
    return value.astimezone(timezone.utc).replace(tzinfo=None)


def _is_jalali_month_end(value: tuple[int, int, int]) -> bool:
    year, month, day = value
    if not is_valid_jalali_components(year, month, day):
        return False
    max_day = 31 if month <= 6 else 30 if month <= 11 else 30 if is_valid_jalali_components(year, 12, 30) else 29
    return day == max_day


def _next_jalali_month(value: tuple[int, int, int]) -> tuple[int, int, int]:
    year, month, _day = value
    return (year + 1, 1, 1) if month == 12 else (year, month + 1, 1)

