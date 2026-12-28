"""Shared audit boundaries for atomic Market/FX ingestion."""
from __future__ import annotations

import logging
import sqlite3
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from src.authentication import AuthenticatedPrincipal, require_permission_actor, validate_principal
from src.models.audit import IngestionRun


logger = logging.getLogger(__name__)


class IngestionAuditError(RuntimeError):
    """Raised when an ingestion run cannot be durably audited."""


def utc_now_naive() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


def _summary(*, duplicate_count: int, invalid_count: int, codes: list[str]) -> str:
    safe_codes = sorted({code for code in codes if code and code.replace("_", "").isalnum()})
    parts = [f"duplicate_count={duplicate_count}", f"invalid_count={invalid_count}"]
    if safe_codes:
        parts.append("codes=" + ",".join(safe_codes[:30]))
    return "; ".join(parts)


def _log_audit_write_failure(*, attempt: str, exc: Exception) -> None:
    """Log database failure metadata without SQL text, bound parameters, or user data."""
    original = getattr(exc, "orig", None)
    details: dict[str, object] = {
        "attempt": attempt,
        "exception_type": type(exc).__name__,
        "dbapi_error_type": type(original).__name__ if original is not None else None,
    }
    if original is not None:
        sqlstate = getattr(original, "sqlstate", None)
        if sqlstate is not None:
            details["sqlstate"] = str(sqlstate)[:20]
        if isinstance(original, sqlite3.Error):
            # SQLite's error text describes the constraint/locking failure, not bound values.
            details["database_error"] = str(original).replace("\\r", " ").replace("\\n", " ")[:240]
            error_name = getattr(original, "sqlite_errorname", None)
            error_code = getattr(original, "sqlite_errorcode", None)
            if error_name is not None:
                details["sqlite_errorname"] = str(error_name)[:64]
            if error_code is not None:
                details["sqlite_errorcode"] = error_code
    logger.error("Ingestion audit database write failed: %s", " ".join(
        f"{key}={value}" for key, value in details.items() if value is not None
    ))


def create_started_run(
    session: Session, source: str, records_found: int, *,
    feed_profile_version_id: int | None = None,
    principal: AuthenticatedPrincipal | None = None,
) -> tuple[int, bool]:
    """Commit STARTED independently; validate and snapshot an authenticated admin when supplied.

    Principal-less calls remain explicitly unattributed for trusted legacy/system
    callers. Desktop user-facing imports must always supply the live ADMIN principal.
    """
    # Check before DB-backed principal validation, whose queries can autoflush
    # pending caller state before the ingestion boundary is established.
    if session.new or session.dirty or session.deleted:
        raise IngestionAuditError("session has pending caller changes; ingestion boundary refused")

    actor_user_id = None
    actor_role = None
    if principal is not None:
        validate_principal(session, principal)
        if principal.role != "ADMIN":
            raise PermissionError("MARKET_FX_INGEST_ADMIN_REQUIRED")
        require_permission_actor(session, principal, permission="feed_profile.manage")
        actor_user_id = principal.user_id
        actor_role = principal.role
    session.rollback()
    run = IngestionRun(
        source=source, status="STARTED", records_found=records_found,
        feed_profile_version_id=feed_profile_version_id,
        actor_user_id=actor_user_id, actor_role=actor_role,
    )
    try:
        session.add(run)
        session.flush()
        run_id = run.ingestion_id
        session.commit()
        return run_id, True
    except Exception as exc:
        _log_audit_write_failure(attempt="STARTED", exc=exc)
        session.rollback()
    failed = IngestionRun(source=source, status="FAILED", records_found=records_found,
                          feed_profile_version_id=feed_profile_version_id,
                          actor_user_id=actor_user_id, actor_role=actor_role,
                          records_failed=records_found,
                          error_log="STARTED_AUDIT_FAILED; " + _summary(duplicate_count=0,
                                                                       invalid_count=0,
                                                                       codes=["AUDIT_START_FAILED"]),
                          finished_at=utc_now_naive())
    try:
        session.add(failed)
        session.flush()
        failed_id = failed.ingestion_id
        session.commit()
        return failed_id, False
    except Exception as exc:
        _log_audit_write_failure(attempt="FAILED_FALLBACK", exc=exc)
        session.rollback()
        raise IngestionAuditError("unable to persist STARTED or FAILED ingestion audit") from None


def finish_failed_run(session: Session, run_id: int, *, records_found: int,
                      duplicate_count: int, invalid_count: int, codes: list[str]) -> None:
    """Persist FAILED after canonical rollback in its own transaction."""
    session.rollback()
    try:
        run = session.get(IngestionRun, run_id)
        if run is None:
            raise IngestionAuditError("started ingestion audit row is missing")
        run.status = "FAILED"
        run.records_found = records_found
        run.records_inserted = 0
        run.records_updated = 0
        run.records_failed = records_found
        run.error_log = _summary(duplicate_count=duplicate_count,
                                 invalid_count=invalid_count, codes=codes)
        run.finished_at = utc_now_naive()
        session.commit()
    except Exception:
        session.rollback()
        raise IngestionAuditError("unable to persist FAILED ingestion audit") from None


def finish_completed_run(run: IngestionRun, *, records_found: int, records_inserted: int,
                         duplicate_count: int) -> None:
    run.status = "COMPLETED"
    run.records_found = records_found
    run.records_inserted = records_inserted
    run.records_updated = 0
    run.records_failed = 0
    run.error_log = _summary(duplicate_count=duplicate_count, invalid_count=0, codes=[])
    run.finished_at = utc_now_naive()
