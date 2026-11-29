"""Tests for the shared Jalali date contract (src/core/jalali.py)."""

import pytest
from datetime import datetime, timezone

from src.core.jalali import (
    JalaliDate, is_valid_jalali_components, jalali_date_at_utc_cutoff,
    jalali_day_number, jalali_days_between, validate_jalali_date,
)
from src.ingestion.common.parsing import parse_jalali_components
from src.ingestion.market import queries


@pytest.mark.parametrize("value", [(1405, 2, 11), (1404, 6, 31), (1404, 12, 29), (1403, 12, 30)])
def test_valid_jalali_dates_are_returned_unchanged(value):
    assert validate_jalali_date(value, label="d") == value


@pytest.mark.parametrize(
    "value",
    [(1405, 13, 1), (1405, 0, 1), (1405, 2, 0), (1405, 7, 31), (1404, 12, 30), (0, 1, 1), (-5, 1, 1),
     (1405, 2), [1405, 2, 11], "1405-02-11", (1405, 2, "11"), (1405.0, 2, 11), (True, 2, 11), None],
)
def test_invalid_jalali_dates_raise_value_error(value):
    with pytest.raises(ValueError):
        validate_jalali_date(value, label="d")


def test_error_message_carries_label():
    with pytest.raises(ValueError, match="my_label"):
        validate_jalali_date((1405, 13, 1), label="my_label")


def test_query_layer_and_string_parser_share_the_same_rules():
    assert queries.JalaliDate is JalaliDate
    for y, m, d in [(1405, 2, 11), (1404, 12, 30), (1405, 7, 31), (1405, 13, 1), (1405, 2, 0)]:
        parsed = parse_jalali_components(f"{y:04d}-{m:02d}-{d:02d}")
        assert (parsed is not None) == is_valid_jalali_components(y, m, d)
        assert (parsed is not None) == _query_accepts((y, m, d))


def test_jalali_ordinal_handles_month_and_nowruz_boundaries():
    assert jalali_days_between((1404, 1, 31), (1404, 2, 1)) == 1
    assert jalali_days_between((1403, 12, 30), (1404, 1, 1)) == 1
    assert jalali_days_between((1404, 12, 29), (1405, 1, 1)) == 1


def test_jalali_ordinal_accounts_for_leap_esfand():
    assert jalali_day_number((1400, 1, 1)) - jalali_day_number((1399, 1, 1)) == 366
    assert jalali_days_between((1399, 12, 30), (1400, 1, 1)) == 1


def test_utc_cutoff_uses_tehran_local_date_at_midnight_boundary():
    before_midnight = datetime(2025, 3, 20, 20, 29, tzinfo=timezone.utc)
    at_midnight = datetime(2025, 3, 20, 20, 30, tzinfo=timezone.utc)
    assert jalali_date_at_utc_cutoff(before_midnight) == (1403, 12, 30)
    assert jalali_date_at_utc_cutoff(at_midnight) == (1404, 1, 1)


def test_utc_cutoff_rejects_naive_datetime():
    with pytest.raises(ValueError, match="aware datetime"):
        jalali_date_at_utc_cutoff(datetime(2025, 3, 20, 20, 30))


def _query_accepts(value):
    try:
        queries._validate_jalali_date(value, label="d")
    except ValueError:
        return False
    return True
