"""Safe operational logging helpers for desktop UI actions."""
from __future__ import annotations

import logging
from pathlib import Path
import re
import traceback
from types import TracebackType
from typing import Any

logger = logging.getLogger("analyzer.ui.operations")
_SAFE_CODE = re.compile(r"[A-Z0-9_]{1,96}")
_SAFE_OPERATION = re.compile(r"[a-z][a-z0-9_.-]{1,95}")
_SAFE_FRAME_TOKEN = re.compile(r"[^A-Za-z0-9_.-]+")
_UNSAFE_ERROR_CODE = re.compile(r"[^A-Z0-9_]+")


def _safe_frame_token(value: object) -> str:
    if not isinstance(value, str):
        return "unavailable"
    return _SAFE_FRAME_TOKEN.sub("_", value)[:96].strip("._-") or "unavailable"


def _error_code(exc: BaseException) -> str:
    raw_code = getattr(exc, "code", None)
    if isinstance(raw_code, str) and _SAFE_CODE.fullmatch(raw_code):
        return raw_code
    name = _UNSAFE_ERROR_CODE.sub("_", type(exc).__name__.upper()).strip("_")
    fallback = f"EXCEPTION_{name or 'UNKNOWN'}"[:96]
    return fallback if _SAFE_CODE.fullmatch(fallback) else "EXCEPTION_UNKNOWN"


def log_ui_failure(
    operation: str,
    exc: BaseException,
    exc_traceback: TracebackType | None = None,
) -> None:
    """Log a UI operation failure without exception text, secrets, or payloads."""
    if not isinstance(operation, str) or not _SAFE_OPERATION.fullmatch(operation):
        operation = "unknown"
    status_code: Any = getattr(exc, "status_code", None)
    if not isinstance(status_code, int):
        status_code = "unavailable"
    error_code = _error_code(exc)
    frames = traceback.extract_tb(exc_traceback) if exc_traceback is not None else ()
    safe_frames = " > ".join(
        f"{_safe_frame_token(Path(frame.filename).name)}:{frame.lineno}:"
        f"{_safe_frame_token(frame.name)}"
        for frame in frames[-20:]
    ) or "unavailable"
    logger.error(
        "ui_operation_failed operation=%s exception_type=%s api_status=%s error_code=%s traceback_frames=%s",
        operation,
        _safe_frame_token(type(exc).__name__),
        status_code,
        error_code,
        safe_frames,
    )
