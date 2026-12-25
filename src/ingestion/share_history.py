"""Transactional service for manually entered company-total share history."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.core.jalali import validate_jalali_date
from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
from src.models.entity import Company

MAX_SHARES = 9_223_372_036_854_775_807


class ShareObservationError(ValueError):
    """Stable validation failure for manual share-history writes."""

    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


@dataclass(frozen=True, slots=True)
class ShareObservationReceipt:
    share_observation_id: int
    company_id: int
    shares_outstanding: int
    effective_jalali_date: tuple[int, int, int]
    recorded_at_utc: str
    supersedes_observation_id: int | None


def void_share_observation(
    session: Session,
    *,
    company_id: int,
    observation_id: int,
    voided_by: str,
    reason: str,
) -> CanonicalShareObservation:
    """Logically void the latest observation without deleting its audit trail."""
    if type(voided_by) is not str or not voided_by.strip() or len(voided_by.strip()) > 120:
        raise ShareObservationError("SHARE_VOIDED_BY_REQUIRED")
    if type(reason) is not str or not reason.strip() or len(reason.strip()) > 500:
        raise ShareObservationError("SHARE_VOID_REASON_REQUIRED")
    if type(company_id) is not int or company_id <= 0:
        raise ShareObservationError("SHARE_COMPANY_ID_INVALID")
    if type(observation_id) is not int or observation_id <= 0:
        raise ShareObservationError("SHARE_OBSERVATION_ID_INVALID")
    row = session.get(CanonicalShareObservation, observation_id)
    if row is None or row.company_id != company_id:
        raise ShareObservationError("SHARE_OBSERVATION_NOT_FOUND")
    if row.voided_at is not None:
        raise ShareObservationError("SHARE_OBSERVATION_ALREADY_VOIDED")
    successor = session.scalar(select(CanonicalShareObservation.share_observation_id).where(
        CanonicalShareObservation.supersedes_observation_id == observation_id,
    ))
    if successor is not None:
        raise ShareObservationError("SHARE_OBSERVATION_ALREADY_SUPERSEDED")
    row.voided_at = datetime.now(timezone.utc).replace(tzinfo=None)
    row.voided_by = voided_by.strip()
    row.void_reason = reason.strip()
    session.flush()
    return row


def record_share_observation(
    session: Session,
    *,
    company_id: int,
    shares_outstanding: int,
    effective_jalali_date: tuple[int, int, int],
    recorded_by: str,
    change_reason: str,
    supersedes_observation_id: int | None = None,
) -> ShareObservationReceipt:
    """Append a company-total observation; corrections must name their parent.

    ``recorded_at`` is deliberately not accepted from callers. The service
    generates it in UTC. The caller supplies ``recorded_by``; authenticated API
    routes derive it from the principal, while other trusted callers are
    responsible for their actor identity. ``change_reason`` is mandatory for
    every observation/correction. The caller owns the Session transaction and
    must commit after the UI action succeeds.
    """
    if type(recorded_by) is not str or not recorded_by.strip() or len(recorded_by.strip()) > 120:
        raise ShareObservationError("SHARE_RECORDED_BY_REQUIRED")
    if type(change_reason) is not str or not change_reason.strip() or len(change_reason.strip()) > 500:
        raise ShareObservationError("SHARE_CHANGE_REASON_REQUIRED")
    recorded_by = recorded_by.strip()
    change_reason = change_reason.strip()
    if type(company_id) is not int or company_id <= 0:
        raise ShareObservationError("SHARE_COMPANY_ID_INVALID")
    if type(shares_outstanding) is not int or not 0 <= shares_outstanding <= MAX_SHARES:
        raise ShareObservationError("SHARE_COUNT_INVALID")
    try:
        effective = validate_jalali_date(effective_jalali_date,
                                         label="effective_jalali_date")
    except ValueError as exc:
        raise ShareObservationError("SHARE_EFFECTIVE_DATE_INVALID") from exc

    company = session.get(Company, company_id)
    if company is None or not company.is_active:
        raise ShareObservationError("SHARE_COMPANY_NOT_FOUND_OR_INACTIVE")
    lifecycle = session.get(CompanySoftwareLifecycle, company_id)
    if lifecycle is None:
        raise ShareObservationError("COMPANY_SOFTWARE_USE_START_REQUIRED")
    try:
        validate_jalali_date((
            lifecycle.software_use_start_jalali_year,
            lifecycle.software_use_start_jalali_month,
            lifecycle.software_use_start_jalali_day,
        ), label="software_use_start_jalali")
    except ValueError as exc:
        raise ShareObservationError("COMPANY_SOFTWARE_USE_START_INVALID") from exc
    # Lifecycle start records when Analyzer began maintaining the issuer;
    # historical share-effective dates may legitimately precede that date.

    same_date = (
        CanonicalShareObservation.company_id == company_id,
        CanonicalShareObservation.effective_jalali_year == effective[0],
        CanonicalShareObservation.effective_jalali_month == effective[1],
        CanonicalShareObservation.effective_jalali_day == effective[2],
    )
    if supersedes_observation_id is None:
        existing = session.scalar(select(CanonicalShareObservation).where(
            *same_date,
            CanonicalShareObservation.supersedes_observation_id.is_(None),
        ))
        if existing is not None:
            raise ShareObservationError("SHARE_OBSERVATION_EXISTS_CORRECTION_REQUIRED")
    else:
        if type(supersedes_observation_id) is not int or supersedes_observation_id <= 0:
            raise ShareObservationError("SHARE_SUPERSESSION_ID_INVALID")
        previous = session.get(CanonicalShareObservation, supersedes_observation_id)
        if (previous is None or previous.company_id != company_id
                or (previous.effective_jalali_year, previous.effective_jalali_month,
                    previous.effective_jalali_day) != effective):
            raise ShareObservationError("SHARE_SUPERSESSION_IDENTITY_MISMATCH")
        successor = session.scalar(select(CanonicalShareObservation.share_observation_id).where(
            CanonicalShareObservation.supersedes_observation_id == previous.share_observation_id,
        ))
        if successor is not None:
            raise ShareObservationError("SHARE_OBSERVATION_ALREADY_SUPERSEDED")
        if previous.shares_outstanding == shares_outstanding:
            raise ShareObservationError("SHARE_OBSERVATION_DUPLICATE_VALUE")

    row = CanonicalShareObservation(
        company_id=company_id,
        shares_outstanding=shares_outstanding,
        effective_jalali_year=effective[0],
        effective_jalali_month=effective[1],
        effective_jalali_day=effective[2],
        recorded_at=datetime.now(timezone.utc).replace(tzinfo=None),
        recorded_by=recorded_by,
        change_reason=change_reason,
        supersedes_observation_id=supersedes_observation_id,
    )
    # Flush caller-owned pending work before opening the savepoint. SQLAlchemy
    # flushes pending state as part of begin_nested(); keeping that flush outside
    # the IntegrityError handler prevents unrelated caller failures from being
    # mislabeled as a share-observation conflict.
    session.flush()
    try:
        # Isolate a concurrent uniqueness race to this operation. A plain
        # rollback here would also discard unrelated work owned by the caller.
        with session.begin_nested():
            session.add(row)
            session.flush()
            session.refresh(row, attribute_names=["recorded_at"])
    except IntegrityError as exc:
        raise ShareObservationError("SHARE_OBSERVATION_CONFLICT") from exc

    recorded = row.recorded_at
    if recorded.tzinfo is None:
        # SQLite CURRENT_TIMESTAMP is UTC by definition and stored without an
        # offset to match the repository's established SQLAlchemy convention.
        recorded_text = recorded.replace(tzinfo=timezone.utc).isoformat()
    else:
        recorded_text = recorded.astimezone(timezone.utc).isoformat()
    return ShareObservationReceipt(
        share_observation_id=row.share_observation_id,
        company_id=row.company_id,
        shares_outstanding=row.shares_outstanding,
        effective_jalali_date=effective,
        recorded_at_utc=recorded_text,
        supersedes_observation_id=row.supersedes_observation_id,
    )


def set_company_software_use_start(
    session: Session,
    *,
    company_id: int,
    start_jalali_date: tuple[int, int, int],
) -> tuple[int, int, int]:
    """Set the explicit company use-start date without deriving or backfilling it."""
    if type(company_id) is not int or company_id <= 0:
        raise ShareObservationError("SHARE_COMPANY_ID_INVALID")
    try:
        start = validate_jalali_date(start_jalali_date,
                                     label="start_jalali_date")
    except ValueError as exc:
        raise ShareObservationError("COMPANY_SOFTWARE_USE_START_INVALID") from exc
    company = session.get(Company, company_id)
    if company is None or not company.is_active:
        raise ShareObservationError("SHARE_COMPANY_NOT_FOUND_OR_INACTIVE")
    lifecycle = session.get(CompanySoftwareLifecycle, company_id)
    if lifecycle is not None:
        existing = (lifecycle.software_use_start_jalali_year,
                    lifecycle.software_use_start_jalali_month,
                    lifecycle.software_use_start_jalali_day)
        if existing == start:
            return start
        if session.scalar(select(CanonicalShareObservation.share_observation_id).where(
                CanonicalShareObservation.company_id == company_id).limit(1)) is not None:
            raise ShareObservationError("COMPANY_SOFTWARE_USE_START_LOCKED")
        (lifecycle.software_use_start_jalali_year,
         lifecycle.software_use_start_jalali_month,
         lifecycle.software_use_start_jalali_day) = start
    else:
        lifecycle = CompanySoftwareLifecycle(
            company_id=company_id,
            software_use_start_jalali_year=start[0],
            software_use_start_jalali_month=start[1],
            software_use_start_jalali_day=start[2],
        )
        session.add(lifecycle)
    session.flush()
    return start
