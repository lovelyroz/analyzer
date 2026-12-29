"""Administrative database backup endpoint."""
from __future__ import annotations

from src.api.operation_logging import log_api_failure

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from src.api.dependencies import require_permission
from src.authentication import AuthenticatedPrincipal
from src.backup.service import DatabaseBackupError, create_database_backup

router = APIRouter(tags=["system"])


class DatabaseBackupResponse(BaseModel):
    path: str
    size_bytes: int
    integrity: str
    source: str


@router.post("/system/backup", response_model=DatabaseBackupResponse)
def create_database_backup_endpoint(
    _principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
) -> DatabaseBackupResponse:
    try:
        return DatabaseBackupResponse(**create_database_backup())
    except DatabaseBackupError as exc:
        log_api_failure("backup.create_database_backup", exc, exc_traceback=exc.__traceback__)
        status_code = 404 if exc.code == "BACKUP_SOURCE_NOT_FOUND" else 503
        raise HTTPException(status_code=status_code, detail=exc.code) from exc
