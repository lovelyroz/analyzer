"""Safe structured logging for API route operation failures."""
from __future__ import annotations

import logging
import re
from typing import Any

logger = logging.getLogger("analyzer.api.operations")
_SAFE_CODE = re.compile(r"[A-Z0-9_]{1,96}")
_SAFE_OPERATION = re.compile(r"[a-z][a-z0-9_.-]{1,95}")


def log_api_failure(
    operation: str,
    exc: BaseException,
    *,
    level: int = logging.ERROR,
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
    logger.log(
        level,
        "api_operation_failed operation=%s exception_type=%s http_status=%s error_code=%s",
        operation,
        type(exc).__name__,
        status_code,
        error_code,
    )
