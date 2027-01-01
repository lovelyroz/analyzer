"""Safe structured logging for API route operation failures."""
from __future__ import annotations

import logging
from pathlib import Path
import re
import traceback
from contextvars import ContextVar, Token
from types import TracebackType
from typing import Any

logger = logging.getLogger("analyzer.api.operations")
_request_id: ContextVar[str] = ContextVar("analyzer_api_request_id", default="unavailable")


def set_request_id(request_id: str) -> Token[str]:
    """Bind the current request ID to this async execution context."""
    return _request_id.set(request_id)


def reset_request_id(token: Token[str]) -> None:
    """Restore the previous request ID after the request finishes."""
    _request_id.reset(token)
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
    error_code = _error_code(exc)
    frames = traceback.extract_tb(exc_traceback) if exc_traceback is not None else ()
    safe_frames = " > ".join(
        f"{_safe_frame_token(Path(frame.filename).name)}:{frame.lineno}:"
        f"{_safe_frame_token(frame.name)}"
        for frame in frames[-20:]
    ) or "unavailable"
    logger.log(
        level,
        "api_operation_failed request_id=%s operation=%s exception_type=%s http_status=%s error_code=%s traceback_frames=%s",
        _request_id.get(),
        operation,
        _safe_frame_token(type(exc).__name__),
        status_code,
        error_code,
        safe_frames,
    )
