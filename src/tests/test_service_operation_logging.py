from __future__ import annotations

import io
import logging

import pytest

from src.core.service_operation_logging import service_operation


def _capture_service_logs():
    logger = logging.getLogger("analyzer.service")
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    old_level = logger.level
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)
    return logger, stream, handler, old_level


def _restore_service_logs(logger, handler, old_level):
    logger.removeHandler(handler)
    handler.close()
    logger.setLevel(old_level)


def test_service_operation_logs_safe_failure_metadata_only():
    logger, stream, handler, old_level = _capture_service_logs()

    @service_operation("tests.safe_failure")
    def fail():
        raise RuntimeError("password=hunter2 token=private-value")

    try:
        with pytest.raises(RuntimeError):
            fail()
        output = stream.getvalue()
    finally:
        _restore_service_logs(logger, handler, old_level)

    assert "service_operation_started operation=tests.safe_failure" in output
    assert "service_operation_failed operation=tests.safe_failure" in output
    assert "error_type=RuntimeError" in output
    assert "traceback_frames=" in output
    assert "hunter2" not in output
    assert "private-value" not in output
    assert "password=" not in output
    assert "token=" not in output


def test_service_operation_logs_success_and_returns_original_value():
    logger, stream, handler, old_level = _capture_service_logs()

    @service_operation("tests.success")
    def succeed():
        return 42

    try:
        assert succeed() == 42
        output = stream.getvalue()
    finally:
        _restore_service_logs(logger, handler, old_level)

    assert "service_operation_started operation=tests.success" in output
    assert "service_operation_completed operation=tests.success" in output
    assert "duration_ms=" in output


def test_service_operation_rejects_unstable_operation_identifier():
    with pytest.raises(ValueError, match="SERVICE_OPERATION_ID_INVALID"):
        service_operation("unsafe operation")


def test_service_operation_redacts_untrusted_error_code():
    logger, stream, handler, old_level = _capture_service_logs()

    class UnsafeCodeError(RuntimeError):
        code = "password=private-value"

    @service_operation("tests.unsafe_error_code")
    def fail():
        raise UnsafeCodeError("ordinary failure")

    try:
        with pytest.raises(UnsafeCodeError):
            fail()
        output = stream.getvalue()
    finally:
        _restore_service_logs(logger, handler, old_level)

    assert "error_code=EXCEPTION_UNSAFECODEERROR" in output
    assert "private-value" not in output
    assert "password=" not in output


def test_service_operation_sanitizes_exception_type_metadata():
    logger, stream, handler, old_level = _capture_service_logs()
    UnsafeError = type("Unsafe\npassword=private-value", (RuntimeError,), {})

    @service_operation("tests.unsafe_exception_type")
    def fail():
        raise UnsafeError("ordinary failure")

    try:
        with pytest.raises(UnsafeError):
            fail()
        output = stream.getvalue()
    finally:
        _restore_service_logs(logger, handler, old_level)

    assert "error_type=Unsafe_password_private-value" in output
    assert "error_code=EXCEPTION_UNSAFE_PASSWORD_PRIVATE_VALUE" in output
    assert "password=" not in output


@pytest.mark.parametrize(
    ("class_name", "expected"),
    [
        ("Unsafe-password.value", "EXCEPTION_UNSAFE_PASSWORD_VALUE"),
        ("!!!", "EXCEPTION_UNKNOWN"),
    ],
)
def test_service_operation_fallback_error_code_is_safe(class_name, expected):
    logger, stream, handler, old_level = _capture_service_logs()
    failure_type = type(class_name, (RuntimeError,), {})

    @service_operation("tests.fallback_error_code")
    def fail():
        raise failure_type("ordinary failure")

    try:
        with pytest.raises(failure_type):
            fail()
        output = stream.getvalue()
    finally:
        _restore_service_logs(logger, handler, old_level)

    assert f"error_code={expected}" in output
