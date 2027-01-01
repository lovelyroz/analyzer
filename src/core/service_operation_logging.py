"""Safe operation-level telemetry for synchronous domain services.

The decorator records operation boundaries without serializing arguments,
exception messages, SQL, payloads, or local variables.
"""
from __future__ import annotations

from functools import wraps
import logging
from pathlib import Path
import re
import time
import traceback
from typing import Callable, TypeVar, cast

_F = TypeVar("_F", bound=Callable)
_OPERATION_RE = re.compile(r"[a-z][a-z0-9_.-]{1,95}")
_ERROR_CODE_RE = re.compile(r"[A-Z0-9_]{1,96}")
_SAFE_METADATA_RE = re.compile(r"[^A-Za-z0-9_.-]+")
_UNSAFE_ERROR_CODE_RE = re.compile(r"[^A-Z0-9_]+")
_logger = logging.getLogger("analyzer.service")


def _safe_metadata_token(value: object) -> str:
    """Keep metadata fields single-line and bounded, without raw values."""
    if not isinstance(value, str):
        return "UNAVAILABLE"
    token = _SAFE_METADATA_RE.sub("_", value)[:96].strip("._-")
    return token or "UNAVAILABLE"


def _error_code(exc: BaseException) -> str:
    raw_code = getattr(exc, "code", None)
    if isinstance(raw_code, str) and _ERROR_CODE_RE.fullmatch(raw_code):
        return raw_code
    name = _UNSAFE_ERROR_CODE_RE.sub("_", type(exc).__name__.upper()).strip("_")
    fallback = f"EXCEPTION_{name or 'UNKNOWN'}"[:96]
    return fallback if _ERROR_CODE_RE.fullmatch(fallback) else "EXCEPTION_UNKNOWN"


def service_operation(operation: str):
    """Log start, completion, and safe failure metadata for a service call."""
    if not isinstance(operation, str) or not _OPERATION_RE.fullmatch(operation):
        raise ValueError("SERVICE_OPERATION_ID_INVALID")

    def decorate(function: _F) -> _F:
        @wraps(function)
        def wrapped(*args, **kwargs):
            started = time.perf_counter()
            _logger.info("service_operation_started operation=%s", operation)
            try:
                result = function(*args, **kwargs)
            except Exception as exc:
                duration_ms = round((time.perf_counter() - started) * 1000, 3)
                error_code = _error_code(exc)
                frames = []
                tb = exc.__traceback__
                if tb is not None:
                    for frame in traceback.extract_tb(tb):
                        filename = _safe_metadata_token(Path(frame.filename).name)
                        function_name = _safe_metadata_token(frame.name)
                        frames.append(f"{filename}:{frame.lineno}:{function_name}")
                _logger.error(
                    "service_operation_failed operation=%s duration_ms=%s "
                    "error_type=%s error_code=%s traceback_frames=%s",
                    operation, duration_ms, _safe_metadata_token(type(exc).__name__),
                    error_code, ";".join(frames[-12:]) or "UNAVAILABLE",
                )
                raise
            duration_ms = round((time.perf_counter() - started) * 1000, 3)
            _logger.info(
                "service_operation_completed operation=%s duration_ms=%s",
                operation, duration_ms,
            )
            return result

        return cast(_F, wrapped)

    return decorate
