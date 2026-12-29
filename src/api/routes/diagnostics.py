"""Admin-only, sanitized operational log diagnostics."""
from __future__ import annotations

from typing import Literal
import logging

from fastapi import APIRouter, Depends, Query

from src.api.dependencies import require_permission
from src.authentication import AuthenticatedPrincipal
from src.core.log_diagnostics import read_log_events

router = APIRouter(prefix="/system", tags=["diagnostics"])
diagnostics_logger = logging.getLogger("analyzer.api.diagnostics")


@router.get("/logs")
def read_operational_logs(
    component: Literal["api", "desktop"] = Query(default="api"),
    severity: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] | None = None,
    pid: int | None = Query(default=None, gt=0),
    operation_id: str | None = Query(default=None, min_length=1, max_length=80, pattern=r"^[A-Za-z0-9_.:-]+$"),
    request_id: str | None = Query(default=None, min_length=32, max_length=32, pattern=r"^[0-9a-f]{32}$"),
    limit: int = Query(default=100, ge=1, le=500),
    _principal: AuthenticatedPrincipal = Depends(require_permission("logs.view")),
) -> dict[str, object]:
    events = read_log_events(
        component=component,
        severity=severity,
        pid=pid,
        operation_id=operation_id,
        request_id=request_id,
        limit=limit,
    )
    diagnostics_logger.info(
        "log_diagnostics_accessed actor_user_id=%s component=%s filter_severity=%s filter_pid=%s filter_operation_id=%s filter_request_id=%s returned_count=%s",
        _principal.user_id,
        component,
        severity or "ANY",
        pid if pid is not None else "ANY",
        operation_id or "ANY",
        request_id or "ANY",
        len(events),
    )
    return {"count": len(events), "events": events}
