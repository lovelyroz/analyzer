from __future__ import annotations

import logging
from pathlib import Path

import pytest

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
    assert "error_code=EXCEPTION_UNSAFEFAILURE" in content
    assert "secret" not in content
    assert "private" not in content


@pytest.mark.parametrize(
    ("class_name", "expected"),
    [
        ("Unsafe-password.value", "EXCEPTION_UNSAFE_PASSWORD_VALUE"),
        ("!!!", "EXCEPTION_UNKNOWN"),
    ],
)
def test_api_failure_log_generates_safe_fallback_code(
    tmp_path: Path, class_name: str, expected: str,
) -> None:
    component = (
        "api_fallback_unknown"
        if expected == "EXCEPTION_UNKNOWN"
        else "api_fallback_safe"
    )
    path = configure_logging(component, log_dir=tmp_path)
    failure_type = type(class_name, (RuntimeError,), {})
    log_api_failure("companies.create", failure_type("private"))

    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    assert f"error_code={expected}" in path.read_text(encoding="utf-8")
