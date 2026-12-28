from __future__ import annotations

import logging
from pathlib import Path

from src.core.logging_config import configure_logging


def test_configure_logging_writes_structured_process_log(tmp_path: Path) -> None:
    path = configure_logging("test_component", log_dir=tmp_path)
    logging.getLogger("analyzer.test").info("operation_completed operation_id=abc123")
    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "logging_initialized" in content
    assert "operation_completed" in content
    assert "pid=" in content


def test_configure_logging_redacts_common_secret_fields(tmp_path: Path) -> None:
    path = configure_logging("test_redaction", log_dir=tmp_path)
    logging.getLogger("analyzer.test").error(
        "request_failed password=hunter2 token=abc123 authorization: Bearer xyz987"
    )
    for handler in logging.getLogger().handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "hunter2" not in content
    assert "abc123" not in content
    assert "xyz987" not in content
    assert content.count("[REDACTED]") >= 3


def test_configure_logging_is_idempotent_for_same_process_and_component(tmp_path: Path) -> None:
    first = configure_logging("idempotent", log_dir=tmp_path)
    handlers_before = tuple(logging.getLogger().handlers)
    second = configure_logging("idempotent", log_dir=tmp_path)

    assert first == second
    assert tuple(logging.getLogger().handlers) == handlers_before
