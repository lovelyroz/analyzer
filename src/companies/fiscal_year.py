"""Deterministic twelve-month Jalali fiscal-year boundary calculation.

The company supplies only the fiscal-year start month. This module derives the
actual twelve-month interval containing a given Jalali date; it does not infer
or persist company settings and does not assign fiscal-year labels.
"""
from __future__ import annotations

from datetime import timedelta

import jdatetime

from src.core.jalali import JalaliDate, validate_jalali_date


def fiscal_year_bounds_for_date(
    reference_date: object,
    fiscal_year_start_month: int,
) -> tuple[JalaliDate, JalaliDate]:
    """Return the inclusive Jalali fiscal-year interval containing a date.

    Day 1 of the configured month is the start. The end is the day immediately
    before the next year's start, preserving the twelve-calendar-month rule.
    """
    if (type(fiscal_year_start_month) is not int
            or not 1 <= fiscal_year_start_month <= 12):
        raise ValueError("fiscal_year_start_month must be an integer from 1 to 12")

    year, month, _day = validate_jalali_date(
        reference_date, label="reference_date",
    )
    start_year = year if month >= fiscal_year_start_month else year - 1
    if start_year < 1:
        raise ValueError("fiscal year start precedes the supported Jalali calendar")

    start = (start_year, fiscal_year_start_month, 1)
    next_start = jdatetime.date(start_year + 1, fiscal_year_start_month, 1)
    end_date = next_start - timedelta(days=1)
    end = (end_date.year, end_date.month, end_date.day)
    return start, end
