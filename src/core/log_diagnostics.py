"""Read-only, allowlisted operational log diagnostics.

Only process-scoped API and desktop logs are considered. Raw log messages,
tracebacks, bootstrap stdout, and arbitrary paths are never returned.
"""
from __future__ import annotations

import os
import re
import stat
from datetime import datetime
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

LOG_DIRECTORY = Path(__file__).resolve().parents[2] / "logs"
_MAX_READ_BYTES = 256 * 1024
_MAX_RESULTS = 500
_MAX_FILES = 32
_FILE_NAME = re.compile(r"^(?P<component>api|desktop)(?:-(?P<pid>[0-9]{1,10}))?\.log(?:\.[1-5])?$")
_HEADER = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z) (?P<severity>DEBUG|INFO|WARNING|ERROR|CRITICAL) "
    r"(?P<logger>[A-Za-z0-9_.-]{1,120}) pid=(?P<pid>[0-9]{1,10}) "
    r"thread=(?P<thread>[A-Za-z0-9_.-]{1,80}) (?P<message>.*)$"
)
_EVENT = re.compile(r"^(?P<event>[a-z][a-z0-9_]{1,79})(?:\s|$)")
_SAFE_VALUE = re.compile(r"^[A-Za-z0-9_.:/@+-]{1,160}$")
_OPERATION_ID = re.compile(r"^[A-Za-z0-9_.:-]{1,80}$")
_REQUEST_ID = re.compile(r"^[0-9a-f]{32}$")
_TEHRAN_TIMEZONE = ZoneInfo("Asia/Tehran")


def _format_tehran_timestamp(timestamp: str) -> str:
    """Convert a canonical UTC timestamp to an explicit Tehran display value."""
    parsed = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    if parsed.utcoffset() is None:
        raise ValueError("LOG_TIMESTAMP_MUST_BE_TIMEZONE_AWARE")
    return parsed.astimezone(_TEHRAN_TIMEZONE).isoformat(sep=" ", timespec="auto")
_ALLOWED_FIELDS = {
    "operation_id", "request_id", "component", "method", "status",
    "http_status", "error_code", "exception_type", "duration_ms", "port",
    "exit_code", "level", "rows", "records_found", "records_inserted",
    "records_failed", "records_duplicated", "records_invalid",
    "actor_user_id", "filter_severity", "filter_pid", "filter_operation_id",
    "filter_request_id", "returned_count",
}


def _safe_record(line: str) -> dict[str, Any] | None:
    match = _HEADER.match(line.rstrip("\r\n"))
    if match is None:
        return None
    message = match.group("message")
    event_match = _EVENT.match(message)
    if event_match is None:
        return None
    try:
        display_timestamp = _format_tehran_timestamp(match.group("timestamp"))
    except (ValueError, OverflowError):
        return None
    record: dict[str, Any] = {
        "timestamp": match.group("timestamp"),
        "display_timestamp": display_timestamp,
        "severity": match.group("severity"),
        "logger": match.group("logger"),
        "pid": int(match.group("pid")),
        "event": event_match.group("event"),
    }
    # Expose only explicitly allowlisted, strictly validated key/value tokens.
    # request_id is exposed only when it matches the server-generated UUID hex format.
    for token in message[event_match.end():].split():
        if "=" not in token:
            continue
        key, value = token.split("=", 1)
        if key not in _ALLOWED_FIELDS or not _SAFE_VALUE.fullmatch(value):
            continue
        if key in {"operation_id", "filter_operation_id"} and not _OPERATION_ID.fullmatch(value):
            continue
        if key in {"request_id", "filter_request_id"} and not _REQUEST_ID.fullmatch(value):
            continue
        record[key] = value
    return record


def read_log_events(
    *,
    component: str = "api",
    severity: str | None = None,
    pid: int | None = None,
    operation_id: str | None = None,
    request_id: str | None = None,
    limit: int = 100,
    log_directory: Path | None = None,
) -> list[dict[str, Any]]:
    """Return bounded, sanitized metadata events from known log files only."""
    if component not in {"api", "desktop"}:
        raise ValueError("LOG_COMPONENT_INVALID")
    if severity is not None and severity not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
        raise ValueError("LOG_SEVERITY_INVALID")
    if pid is not None and (isinstance(pid, bool) or pid <= 0):
        raise ValueError("LOG_PID_INVALID")
    if operation_id is not None and not _OPERATION_ID.fullmatch(operation_id):
        raise ValueError("LOG_OPERATION_ID_INVALID")
    if request_id is not None and not _REQUEST_ID.fullmatch(request_id):
        raise ValueError("LOG_REQUEST_ID_INVALID")
    if isinstance(limit, bool) or not 1 <= limit <= _MAX_RESULTS:
        raise ValueError("LOG_LIMIT_INVALID")

    configured_root = log_directory if log_directory is not None else LOG_DIRECTORY
    # Do not follow a substituted default log-directory symlink.
    if configured_root.is_symlink():
        return []
    root = configured_root.resolve()
    if not root.is_dir():
        return []
    candidates: list[tuple[int, Path]] = []
    try:
        log_paths = tuple(root.iterdir())
    except OSError:
        return []
    for path in log_paths:
        name_match = _FILE_NAME.fullmatch(path.name)
        if name_match is None or name_match.group("component") != component:
            continue
        file_pid = int(name_match.group("pid")) if name_match.group("pid") else None
        if pid is not None and file_pid != pid:
            continue
        try:
            if path.is_symlink() or path.resolve().parent != root or not path.is_file():
                continue
            candidates.append((file_pid or 0, path))
        except OSError:
            continue

    records: list[dict[str, Any]] = []
    ordered_candidates = sorted(candidates, key=lambda item: (item[0], item[1].name))[-_MAX_FILES:]
    for file_pid, path in ordered_candidates:
        descriptor = None
        try:
            flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
            descriptor = os.open(path, flags)
            if not stat.S_ISREG(os.fstat(descriptor).st_mode):
                continue
            with os.fdopen(descriptor, "rb") as stream:
                descriptor = None
                stream.seek(0, 2)
                size = stream.tell()
                stream.seek(max(0, size - _MAX_READ_BYTES))
                raw = stream.read(_MAX_READ_BYTES)
        except OSError:
            continue
        finally:
            if descriptor is not None:
                os.close(descriptor)
        text = raw.decode("utf-8", errors="replace")
        lines = text.splitlines()
        # If the read began mid-line, discard the potentially truncated record.
        if size > _MAX_READ_BYTES and lines:
            lines = lines[1:]
        for line in lines:
            record = _safe_record(line)
            if record is None:
                continue
            if severity is not None and record["severity"] != severity:
                continue
            if pid is not None and record["pid"] != pid:
                continue
            if operation_id is not None and record.get("operation_id") != operation_id:
                continue
            if request_id is not None and record.get("request_id") != request_id:
                continue
            record["source_component"] = component
            records.append(record)
    records.sort(key=lambda item: (item["timestamp"], item["pid"]))
    return records[-limit:]
