import pytest

from src.companies.fiscal_year import fiscal_year_bounds_for_date


def test_farvardin_start_derives_twelve_month_interval():
    start, end = fiscal_year_bounds_for_date((1403, 6, 31), 1)
    assert start == (1403, 1, 1)
    assert end[0:2] == (1403, 12)
    assert end[2] in (29, 30)


def test_non_farvardin_start_uses_previous_jalali_year_before_start_month():
    start, end = fiscal_year_bounds_for_date((1404, 2, 15), 10)
    assert start == (1403, 10, 1)
    assert end == (1404, 9, 31)


def test_date_on_start_month_belongs_to_new_fiscal_year():
    assert fiscal_year_bounds_for_date((1404, 10, 1), 10) == (
        (1404, 10, 1), (1405, 9, 30),
    )


@pytest.mark.parametrize("month", [0, 13, True, 1.0, "1", None])
def test_invalid_fiscal_year_start_month_is_rejected(month):
    with pytest.raises(ValueError, match="fiscal_year_start_month"):
        fiscal_year_bounds_for_date((1404, 2, 15), month)


@pytest.mark.parametrize("date", [
    (1404, 13, 1), (1404, 7, 32), (1404, 1, 0), [1404, 1, 1],
])
def test_invalid_reference_date_is_rejected(date):
    with pytest.raises(ValueError):
        fiscal_year_bounds_for_date(date, 1)
