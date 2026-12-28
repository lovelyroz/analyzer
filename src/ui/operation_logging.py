"""Safe operational logging helpers for desktop UI actions."""
from __future__ import annotations

import logging
import re
from typing import Any

logger = logging.getLogger("analyzer.ui.operations")
_SAFE_CODE = re.compile(r"[A-Z0-9_]{1,96}")
_SAFE_OPERATION = re.compile(r"[a-z][a-z0-9_.-]{1,95}")


def log_ui_failure(operation: str, exc: BaseException) -> None:
    """Log a UI operation failure without exception text, secrets, or payloads."""
    if not isinstance(operation, str) or not _SAFE_OPERATION.fullmatch(operation):
        operation = "unknown"
    status_code: Any = getattr(exc, "status_code", None)
    if not isinstance(status_code, int):
        status_code = "unavailable"
    error_code = getattr(exc, "code", None)
    if not isinstance(error_code, str) or not _SAFE_CODE.fullmatch(error_code):
        error_code = "unavailable"
    logger.error(
        "ui_operation_failed operation=%s exception_type=%s api_status=%s error_code=%s",
        operation,
        type(exc).__name__,
        status_code,
        error_code,
    )
