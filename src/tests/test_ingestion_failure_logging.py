from __future__ import annotations

import logging
from types import SimpleNamespace

from src.ingestion.fx import adapter as fx_adapter
from src.ingestion.fx import ingestion as fx_ingestion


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
