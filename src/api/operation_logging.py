"""Safe structured logging for API route operation failures."""
from __future__ import annotations

import logging
import re
import traceback
from types import TracebackType
from typing import Any

logger = logging.getLogger("analyzer.api.operations")
_SAFE_CODE = re.compile(r"[A-Z0-9_]{1,96}")
_SAFE_OPERATION = re.compile(r"[a-z][a-z0-9_.-]{1,95}")


def log_api_failure(
    operation: str,
    exc: BaseException,
    *,
    level: int = logging.ERROR,
    exc_traceback: TracebackType | None = None,
) -> None:
    """Record stable failure metadata without exception messages or request data."""
    if not isinstance(operation, str) or not _SAFE_OPERATION.fullmatch(operation):
        operation = "unknown"
    status_code: Any = getattr(exc, "status_code", None)
    if not isinstance(status_code, int):
        status_code = "unavailable"
    error_code = getattr(exc, "code", None)
    if not isinstance(error_code, str) or not _SAFE_CODE.fullmatch(error_code):
        error_code = "unavailable"
    frames = traceback.extract_tb(exc_traceback) if exc_traceback is not None else ()
    safe_frames = " > ".join(
        f"{frame.filename}:{frame.lineno}:{frame.name}" for frame in frames[-20:]
    ) or "unavailable"
    logger.log(
        level,
        "api_operation_failed operation=%s exception_type=%s http_status=%s error_code=%s traceback_frames=%s",
        operation,
        type(exc).__name__,
        status_code,
        error_code,
        safe_frames,
    )
