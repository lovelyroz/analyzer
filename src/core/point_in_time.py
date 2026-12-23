from datetime import datetime, timezone
from typing import Iterable, TypeVar

from sqlalchemy import and_
from sqlalchemy.orm import Session

from src.models.report import ReportVersion

_VersionT = TypeVar("_VersionT")


class ReportVersionSelectionError(ValueError):
    """Fail-closed error for legacy versions without a defensible PIT order."""


def _stored_utc(value: datetime) -> datetime:
    if not isinstance(value, datetime):
        raise ReportVersionSelectionError("REPORT_VERSION_PUBLICATION_INVALID")
    if value.tzinfo is None:
        return value
    return value.astimezone(timezone.utc).replace(tzinfo=None)


def choose_legacy_report_version(candidates: Iterable[_VersionT]) -> _VersionT | None:
    """Choose one legacy version without inventing the missing audit status.

    Legacy ReportVersion has no audited field. With multiple candidates, the
    missing audit dimension can reverse the approved four-level ranking even
    when restatement state is consistent, so selection fails closed. A
    singleton needs no relative quality ranking.
    """
    rows = list(candidates)
    if not rows:
        return None
    if any(type(getattr(row, "is_restated", None)) is not bool for row in rows):
        raise ReportVersionSelectionError("REPORT_VERSION_RESTATEMENT_UNKNOWN")

    audited = [getattr(row, "is_audited", None) for row in rows]
    if all(type(value) is bool for value in audited):
        qualities = [
            (value, row.is_restated)
            for row, value in zip(rows, audited)
        ]
        best_quality = max(qualities)
        rows = [row for row, quality in zip(rows, qualities) if quality == best_quality]
    elif all(value is None for value in audited):
        if len(rows) > 1:
            raise ReportVersionSelectionError("REPORT_VERSION_AUDIT_STATUS_UNKNOWN")
    else:
        raise ReportVersionSelectionError("REPORT_VERSION_AUDIT_STATUS_UNKNOWN")

    ranked = [(_stored_utc(row.publication_datetime), row) for row in rows]
    latest = max(published for published, _row in ranked)
    matches = [row for published, row in ranked if published == latest]
    if len(matches) != 1:
        raise ReportVersionSelectionError("REPORT_VERSION_PUBLICATION_AMBIGUOUS")
    return matches[0]


def select_report_version(
    session: Session,
    report_id: int,
    cutoff: datetime,
) -> ReportVersion | None:
    """Return the best defensibly ordered legacy version visible at cutoff.

    The legacy schema lacks audit status. If that missing rank could change
    which version wins, or publication times tie, this function raises instead
    of using arrival order, version number, or database ID as a substitute.
    """
    cutoff_utc = _stored_utc(cutoff)
    rows = session.query(ReportVersion).filter(
        and_(
            ReportVersion.report_id == report_id,
            ReportVersion.publication_datetime <= cutoff_utc,
        )
    ).all()
    return choose_legacy_report_version(rows)
