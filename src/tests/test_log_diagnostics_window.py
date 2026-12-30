from __future__ import annotations

from src.ui.log_diagnostics import _format_tehran_timestamp


def test_log_timestamp_is_displayed_in_tehran_timezone() -> None:
    assert _format_tehran_timestamp("2026-12-30T10:00:00Z") == "2026-12-30 13:30:00"


def test_log_timestamp_without_timezone_is_treated_as_utc() -> None:
    assert _format_tehran_timestamp("2026-12-30T10:00:00") == "2026-12-30 13:30:00"


def test_invalid_log_timestamp_is_preserved_for_diagnostics() -> None:
    assert _format_tehran_timestamp("not-a-timestamp") == "not-a-timestamp"
