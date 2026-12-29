from __future__ import annotations

import logging
import sys

from src.scripts import audit_legacy_numeric_storage


def test_numeric_storage_audit_nonzero_result_emits_failure_event(monkeypatch, caplog):
    monkeypatch.setattr(audit_legacy_numeric_storage, "inspect_database", lambda _path: 2)
    monkeypatch.setattr(sys, "argv", ["audit_legacy_numeric_storage.py"])

    with caplog.at_level(logging.ERROR, logger="analyzer.cli"):
        result = audit_legacy_numeric_storage.main()

    assert result == 2
    assert (
        "cli_operation_failed operation=cli.audit_legacy_numeric_storage.main "
        "error_code=AUDIT_FAILED status=2"
    ) in caplog.text
