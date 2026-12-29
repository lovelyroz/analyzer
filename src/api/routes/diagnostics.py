"""Admin-only, sanitized operational log diagnostics."""
from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, Depends, Query

from src.api.dependencies import require_permission
from src.authentication import AuthenticatedPrincipal
from src.core.log_diagnostics import read_log_events

router = APIRouter(prefix="/system", tags=["diagnostics"])


@router.get("/logs")
def read_operational_logs(
    component: Literal["api", "desktop"] = Query(default="api"),
    severity: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] | None = None,
    pid: int | None = Query(default=None, gt=0),
    operation_id: str | None = Query(default=None, min_length=1, max_length=80, pattern=r"^[A-Za-z0-9_.:-]+$"),
    limit: int = Query(default=100, ge=1, le=500),
    _principal: AuthenticatedPrincipal = Depends(require_permission("logs.view")),
) -> dict[str, object]:
    events = read_log_events(
        component=component,
        severity=severity,
        pid=pid,
        operation_id=operation_id,
        limit=limit,
    )
    return {"count": len(events), "events": events}
