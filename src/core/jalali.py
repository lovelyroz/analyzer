"""Shared Jalali (Persian) calendar date contract.

A ``JalaliDate`` is a plain ``(year, month, day)`` tuple of integers. Values are
compared numerically, component by component; no Gregorian ``datetime`` is ever
constructed from, or inferred for, Jalali components. This module depends only
on ``jdatetime`` so that the market engine, the ingestion layer and the query
layer can all share one definition without importing each other.
"""

from datetime import datetime, timezone
from typing import Tuple
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import jdatetime

JalaliDate = Tuple[int, int, int]


def is_valid_jalali_components(year: int, month: int, day: int) -> bool:
    """Return whether integer components form a real Jalali calendar date.

    ``jdatetime.date`` is used only as a month-length / leap-year validator; the
    result is never converted to or stored in another calendar.
    """
    if year < 1 or not (1 <= month <= 12 and 1 <= day <= 31):
        return False
    try:
        jdatetime.date(year, month, day)
    except (TypeError, ValueError, OverflowError):
        return False
    return True


def validate_jalali_date(value: object, *, label: str) -> JalaliDate:
    """Return ``value`` unchanged if it is a valid ``JalaliDate``.

    Anything else (wrong container, non-``int`` parts including ``bool``,
    strings, or an impossible date) raises ``ValueError``.
    """
    if (
        not isinstance(value, tuple)
        or len(value) != 3
        or any(type(part) is not int for part in value)
    ):
        raise ValueError(f"{label} must be a (year, month, day) integer tuple")
    year, month, day = value
    if not is_valid_jalali_components(year, month, day):
        raise ValueError(f"{label} is not a valid Jalali date: {value!r}")
    return year, month, day


def jalali_day_number(value: object, *, label: str = "jalali_date") -> int:
    """Return jdatetime's proleptic Jalali ordinal for a validated date.

    ``jdatetime.date.toordinal`` performs the calendar conversion internally;
    callers never construct a Gregorian date from Jalali components. Its
    ordinal is suitable for integer elapsed-day arithmetic and half-open
    intervals.
    """
    year, month, day = validate_jalali_date(value, label=label)
    return jdatetime.date(year, month, day).toordinal()


def jalali_days_between(start: object, end: object) -> int:
    """Return elapsed days from Jalali ``start`` to ``end`` (end exclusive)."""
    distance = jalali_day_number(end, label="jalali_end") - jalali_day_number(
        start, label="jalali_start",
    )
    if distance < 0:
        raise ValueError("jalali_end precedes jalali_start")
    return distance


def fiscal_year_bounds(start_year: int, start_month: int) -> tuple[JalaliDate, JalaliDate]:
    """Return the twelve-month Jalali fiscal-year interval for a company setting."""
    if type(start_year) is not int or start_year < 1:
        raise ValueError("start_year must be a positive integer")
    if type(start_month) is not int or not 1 <= start_month <= 12:
        raise ValueError("fiscal year start month must be an integer from 1 to 12")
    start = (start_year, start_month, 1)
    end_year = start_year if start_month == 1 else start_year + 1
    end_month = 12 if start_month == 1 else start_month - 1
    for end_day in (31, 30, 29, 28):
        if is_valid_jalali_components(end_year, end_month, end_day):
            return start, (end_year, end_month, end_day)
    raise ValueError("could not determine Jalali fiscal-year end")


def jalali_date_at_utc_cutoff(cutoff: datetime) -> JalaliDate:
    """Map an aware cutoff instant to its Asia/Tehran Jalali calendar date."""
    if not isinstance(cutoff, datetime) or cutoff.tzinfo is None or cutoff.utcoffset() is None:
        raise ValueError("cutoff must be an aware datetime")
    try:
        local_date = cutoff.astimezone(ZoneInfo("Asia/Tehran")).date()
    except ZoneInfoNotFoundError as exc:
        raise RuntimeError(
            "IANA timezone data is required; install project requirements including tzdata"
        ) from exc
    converted = jdatetime.date.fromgregorian(date=local_date)
    return validate_jalali_date(
        (converted.year, converted.month, converted.day), label="cutoff_jalali_date",
    )
