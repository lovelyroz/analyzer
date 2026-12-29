from __future__ import annotations

import logging
from pathlib import Path

from src.api.operation_logging import log_api_failure, reset_request_id, set_request_id
from src.core.logging_config import configure_logging


def test_api_route_failure_log_omits_raw_exception_text(tmp_path: Path) -> None:
    path = configure_logging("api_operation_test", log_dir=tmp_path)

    class RouteFailure(RuntimeError):
        code = "DATABASE_CONSTRAINT_CONFLICT"

    token = set_request_id("api-operation-test-42")
    try:
        try:
            raise RouteFailure("password=hunter2 token=private-value")
        except RouteFailure as exc:
            log_api_failure("companies.create", exc, exc_traceback=exc.__traceback__)
    finally:
        reset_request_id(token)

    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "api_operation_failed" in content
    assert "companies.create" in content
    assert "request_id=api-operation-test-42" in content
    assert "exception_type=RouteFailure" in content
    assert "error_code=DATABASE_CONSTRAINT_CONFLICT" in content
    assert "traceback_frames=" in content
    assert "hunter2" not in content
    assert "private-value" not in content
    assert str(tmp_path) not in content


def test_api_route_failure_log_sanitizes_event_and_error_codes(tmp_path: Path) -> None:
    path = configure_logging("api_operation_safety_test", log_dir=tmp_path)

    class UnsafeFailure(RuntimeError):
        code = "unsafe error value with spaces"

    log_api_failure("companies.create password=secret", UnsafeFailure("private"))

    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "operation=unknown" in content
    assert "error_code=unavailable" in content
    assert "secret" not in content
    assert "private" not in content
