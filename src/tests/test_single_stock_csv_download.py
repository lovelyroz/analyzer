import pytest

from src.ui.market_fx_import import _parse_jalali_date_text


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("1405-02-11", (1405, 2, 11)),
        ("1404-06-31", (1404, 6, 31)),
        ("1403-12-30", (1403, 12, 30)),
    ],
)
def test_parse_valid_jalali_date_text(value, expected):
    assert _parse_jalali_date_text(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        "1405-13-01",
        "1405-00-01",
        "1405-02-00",
        "1405-07-31",
        "1404-12-30",
        "1405-2-11",
        "1405/02/11",
        "1405-02-1x",
        "1405-02-11-extra",
    ],
)
def test_reject_invalid_jalali_date_text(value):
    with pytest.raises(ValueError):
        _parse_jalali_date_text(value)
