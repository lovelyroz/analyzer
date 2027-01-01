from __future__ import annotations

import logging
from pathlib import Path

import pytest

from src.core.logging_config import configure_logging
from src.ui.operation_logging import log_ui_failure


def test_ui_failure_log_omits_raw_exception_text_and_keeps_safe_diagnostics(
    tmp_path: Path,
) -> None:
    path = configure_logging("ui_operation_test", log_dir=tmp_path)

    class ApiFailure(RuntimeError):
        status_code = 503
        code = "UPSTREAM_UNAVAILABLE"

    failure = ApiFailure("password=hunter2 token=private-value")
    log_ui_failure("market_import.upload_csv", failure)

    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "ui_operation_failed" in content
    assert "market_import.upload_csv" in content
    assert "exception_type=ApiFailure" in content
    assert "api_status=503" in content
    assert "error_code=UPSTREAM_UNAVAILABLE" in content
    assert "hunter2" not in content
    assert "private-value" not in content
    assert "password=" not in content


def test_ui_failure_log_rejects_untrusted_event_identifiers(tmp_path: Path) -> None:
    path = configure_logging("ui_operation_identifier_test", log_dir=tmp_path)

    log_ui_failure("bad operation password=secret", RuntimeError("private message"))

    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "operation=unknown" in content
    assert "secret" not in content
    assert "private message" not in content


@pytest.mark.parametrize(
    ("class_name", "expected"),
    [
        ("Unsafe-password.value", "EXCEPTION_UNSAFE_PASSWORD_VALUE"),
        ("!!!", "EXCEPTION_UNKNOWN"),
    ],
)
def test_ui_failure_log_generates_safe_fallback_code(
    tmp_path: Path, class_name: str, expected: str,
) -> None:
    component = (
        "ui_fallback_unknown"
        if expected == "EXCEPTION_UNKNOWN"
        else "ui_fallback_safe"
    )
    path = configure_logging(component, log_dir=tmp_path)
    failure_type = type(class_name, (RuntimeError,), {})
    log_ui_failure("desktop.action", failure_type("private"))

    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    assert f"error_code={expected}" in path.read_text(encoding="utf-8")



def test_ui_failure_log_keeps_traceback_frames_but_not_source_or_exception_text(
    tmp_path: Path,
) -> None:
    path = configure_logging("ui_traceback_test", log_dir=tmp_path)

    def fail_with_sensitive_text() -> None:
        raise RuntimeError("customer-token=private-value")

    try:
        fail_with_sensitive_text()
    except RuntimeError as exc:
        log_ui_failure("desktop.tk_callback", exc, exc.__traceback__)

    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "traceback_frames=" in content
    assert "fail_with_sensitive_text" in content
    assert "private-value" not in content
    assert "customer-token" not in content
    assert str(Path(__file__).resolve().parents[1]) not in content
