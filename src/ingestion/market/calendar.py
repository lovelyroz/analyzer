"""Conservative Tehran exchange calendar primitives.

The weekly session pattern is Saturday-Wednesday. Thursday and Friday are
weekly non-sessions. Public holidays and exceptional exchange closures must
be supplied as dated, sourced overrides; this module never guesses them from
religious-date arithmetic or from missing price rows.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import Mapping

from src.ingestion.common.parsing import parse_jalali_components


class CalendarStatus(str, Enum):
    WEEKLY_CLOSED = "WEEKLY_CLOSED"
    CONFIRMED_EXCHANGE_CLOSED = "CONFIRMED_EXCHANGE_CLOSED"
    POTENTIAL_SESSION = "POTENTIAL_SESSION"
    CALENDAR_COVERAGE_UNVERIFIED = "CALENDAR_COVERAGE_UNVERIFIED"
    INVALID_DATE = "INVALID_DATE"


@dataclass(frozen=True)
class CalendarClosure:
    reason: str
    source: str
    source_date: str

    def __post_init__(self) -> None:
        if not self.reason.strip() or not self.source.strip() or not self.source_date.strip():
            raise ValueError("CALENDAR_CLOSURE_REQUIRES_REASON_AND_PROVENANCE")


@dataclass(frozen=True)
class CalendarYearCoverage:
    source: str
    reviewed_on: str
    complete: bool

    def __post_init__(self) -> None:
        if not self.source.strip() or not self.reviewed_on.strip():
            raise ValueError("CALENDAR_COVERAGE_REQUIRES_PROVENANCE")


class IranExchangeCalendar:
    """Classify dates without converting missing observations into no-trade."""

    def __init__(
        self,
        *,
        closures: Mapping[tuple[int, int, int], CalendarClosure] | None = None,
        year_coverage: Mapping[int, CalendarYearCoverage] | None = None,
    ) -> None:
        self._closures = dict(closures or {})
        self._year_coverage = dict(year_coverage or {})

    @staticmethod
    def _gregorian_date(jalali: tuple[int, int, int]) -> date:
        from jdatetime import date as jdate

        return jdate(*jalali).togregorian()

    def classify(self, year: int, month: int, day: int) -> CalendarStatus:
        jalali = parse_jalali_components(f"{year:04}-{month:02}-{day:02}")
        if jalali is None:
            return CalendarStatus.INVALID_DATE

        gregorian = self._gregorian_date(jalali)
        # Python weekday: Monday=0 ... Sunday=6. Tehran market weekly closure:
        # Thursday=3, Friday=4.
        if gregorian.weekday() in (3, 4):
            return CalendarStatus.WEEKLY_CLOSED
        if jalali in self._closures:
            return CalendarStatus.CONFIRMED_EXCHANGE_CLOSED

        coverage = self._year_coverage.get(year)
        if coverage is None or not coverage.complete:
            return CalendarStatus.CALENDAR_COVERAGE_UNVERIFIED
        return CalendarStatus.POTENTIAL_SESSION

    def classify_missing_observation(
        self, year: int, month: int, day: int
    ) -> str:
        """A missing row is closed only on a known non-session; otherwise unresolved."""
        status = self.classify(year, month, day)
        if status in {
            CalendarStatus.WEEKLY_CLOSED,
            CalendarStatus.CONFIRMED_EXCHANGE_CLOSED,
        }:
            return "KNOWN_NON_SESSION"
        return "UNRESOLVED_MISSING_OBSERVATION"

    def classify_explicit_zero_trade(
        self, year: int, month: int, day: int
    ) -> str:
        """Accept zero-trade only when the date is covered as a potential session."""
        status = self.classify(year, month, day)
        if status in {
            CalendarStatus.WEEKLY_CLOSED,
            CalendarStatus.CONFIRMED_EXCHANGE_CLOSED,
            CalendarStatus.INVALID_DATE,
        }:
            return "CONTRADICTORY_ZERO_TRADE_RECORD"
        if status == CalendarStatus.CALENDAR_COVERAGE_UNVERIFIED:
            return "UNRESOLVED_CALENDAR_COVERAGE"
        return "CONFIRMED_NO_TRADE"
