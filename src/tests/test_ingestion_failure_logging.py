from __future__ import annotations

import logging
import sqlite3
from types import SimpleNamespace

from src.ingestion.fx import adapter as fx_adapter
from src.ingestion.fx import ingestion as fx_ingestion
from src.ingestion.common.atomic import _log_audit_write_failure


def test_fx_profile_workbook_read_failure_emits_safe_event(monkeypatch, caplog):
    profile = SimpleNamespace(
        config={
            "rate_type": "OFFICIAL",
            "source_identity": "approved-feed",
            "multiplier": "1",
            "currency_from": "USD",
            "currency_to": "IRR",
        },
        feed_profile_version_id=17,
    )
    sentinel = object()

    monkeypatch.setattr(fx_ingestion, "resolve_profile", lambda *args, **kwargs: profile)

    def fail_parse(*args, **kwargs):
        raise RuntimeError("private workbook content")

    monkeypatch.setattr(fx_adapter, "parse_fx_xlsx", fail_parse)
    captured = {}

    def fake_ingest(*args, **kwargs):
        captured.update(kwargs)
        return sentinel

    monkeypatch.setattr(fx_ingestion, "ingest_fx_rates", fake_ingest)

    with caplog.at_level(logging.WARNING, logger="analyzer.ingestion.fx"):
        result = fx_ingestion.ingest_fx_xlsx_for_profile(
            object(),
            "private-file.xlsx",
            profile_key="approved",
            version_number=1,
        )

    assert result is sentinel
    assert captured["_prevalidation_errors"] == ("FX_WORKBOOK_READ_FAILED",)
    assert captured["_feed_profile_version_id"] == 17
    assert (
        "fx_workbook_parse_failed operation=ingestion.fx.ingest_fx_xlsx_for_profile "
        "failure_code=FX_WORKBOOK_READ_FAILED"
    ) in caplog.text
    assert "private workbook content" not in caplog.text



def test_audit_database_failure_log_omits_raw_sqlite_error_text(tmp_path):
    from src.core.logging_config import configure_logging

    path = configure_logging("ingestion_audit_failure_test", log_dir=tmp_path)
    error = sqlite3.OperationalError(
        "unable to open database file C:\\\\private\\\\tenant.db token=secret-value"
    )
    _log_audit_write_failure(attempt="STARTED", exc=error)
    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "Ingestion audit database write failed" in content
    assert "exception_type=OperationalError" in content
    assert "unable to open database file" not in content
    assert "tenant.db" not in content
    assert "secret-value" not in content
    assert "database_error=" not in content
