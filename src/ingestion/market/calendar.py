"""Conservative Tehran equity-exchange calendar primitives.

The weekly session pattern is Saturday-Wednesday. Thursday and Friday are
weekly non-sessions. Public holidays and exceptional exchange closures must
be supplied as dated, sourced overrides; this module never guesses them from
religious-date arithmetic or from missing price rows.

The built-in 1405 ledger is deliberately partial: it records a few sourced
historical equity-market suspensions, but does not declare the year complete.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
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


def reviewed_partial_1405_equity_closures() -> dict[tuple[int, int, int], CalendarClosure]:
    """Return only specifically evidenced 1405 equity-market suspensions.

    Sources report the equity-market suspension from 1404-12-09 through the
    reopening on 1405-02-29, a separate 1405-04-13..15 closure, and the
    1405-10-01 closure. The resulting annual ledger remains incomplete.
    """
    from jdatetime import date as jdate

    closures: dict[tuple[int, int, int], CalendarClosure] = {}
    reopening_source = "https://www.iranintl.com/202605191805"
    current = jdate(1405, 1, 1)
    final = jdate(1405, 2, 28)
    while current <= final:
        key = (current.year, current.month, current.day)
        closures[key] = CalendarClosure(
            reason="Equity-market suspension; market reopening reported for 1405-02-29",
            source=reopening_source,
            source_date="2026-05-19",
        )
        current += timedelta(days=1)

    july_source = "https://www.tasnimnews.ir/fa/news/1405/04/10/3630449/"
    for day in (13, 14, 15):
        closures[(1405, 4, day)] = CalendarClosure(
            reason="Council-approved suspension of the capital market",
            source=july_source,
            source_date="2026-07-01",
        )

    # National calendar: final 1405 calendar prepared by the Calendar
    # Center of the University of Tehran Institute of Geophysics. These dates
    # are national public holidays; the annual ledger remains incomplete
    # because exceptional exchange sessions/closures must also be reviewed.
    official_calendar_source = (
        "https://www.avazehgostar.com/file/pdf/calendar_1405"
    )
    official_holidays = (
        (1405, 1, 1), (1405, 1, 2), (1405, 1, 3), (1405, 1, 4),
        (1405, 1, 12), (1405, 1, 13), (1405, 1, 25),
        (1405, 3, 6), (1405, 3, 14), (1405, 3, 15),
        (1405, 4, 3), (1405, 4, 4),
        (1405, 5, 13), (1405, 5, 21), (1405, 5, 22), (1405, 5, 30),
        (1405, 6, 8), (1405, 8, 22),
        (1405, 10, 2), (1405, 10, 16),
        (1405, 11, 4), (1405, 11, 22),
        (1405, 12, 1), (1405, 12, 19), (1405, 12, 20), (1405, 12, 29),
    )
    for year, month, day in official_holidays:
        closures.setdefault(
            (year, month, day),
            CalendarClosure(
                reason="Official national public holiday in the final 1405 calendar",
                source=official_calendar_source,
                source_date="Final 1405 calendar; exact publication day not established",
            ),
        )

    # A separate, exceptional nationwide decree closed all exchanges on 1405-10-01.
    december_source = (
        "https://newsmedia.tasnimnews.ir/fa/news/1405/09/30/3778352/"
    )
    closures[(1405, 10, 1)] = CalendarClosure(
        reason="All exchanges closed following nationwide closure decree",
        source=december_source,
        source_date="2026-12-21",
    )
    return closures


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

    @classmethod
    def for_equity_market(cls) -> "IranExchangeCalendar":
        """Build a sourced but explicitly incomplete equity-market ledger."""
        return cls(
            closures=reviewed_partial_1405_equity_closures(),
            year_coverage={
                1405: CalendarYearCoverage(
                    source=(
                        "Partial sourced equity-closure ledger; see "
                        "reviewed_partial_1405_equity_closures"
                    ),
                    reviewed_on="2026-12-27",
                    complete=False,
                )
            },
        )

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


@dataclass(frozen=True)
class SymbolCalendarCoverage:
    complete: bool
    confirmed_no_trade_dates: tuple[tuple[int, int, int], ...]
    known_non_session_dates: tuple[tuple[int, int, int], ...]
    unresolved_dates: tuple[tuple[int, int, int], ...]
    contradictory_dates: tuple[tuple[int, int, int], ...]


def validate_symbol_calendar_coverage(
    provider_result,
    start_date: str,
    end_date: str,
    calendar: IranExchangeCalendar,
) -> SymbolCalendarCoverage:
    """Validate all dates in a provider interval without imputing absent prices."""
    start = parse_jalali_components(start_date)
    end = parse_jalali_components(end_date)
    if start is None or end is None or start > end:
        raise ValueError("INVALID_JALALI_COVERAGE_RANGE")

    from jdatetime import date as jdate

    traded = {
        (row.jalali_year, row.jalali_month, row.jalali_day)
        for row in getattr(provider_result, "rows", ())
    }
    zero_trade = set(getattr(provider_result, "zero_trade_observations", ()))
    contradictory: set[tuple[int, int, int]] = set()
    unresolved: set[tuple[int, int, int]] = set()
    confirmed_no_trade: set[tuple[int, int, int]] = set()
    known_non_session: set[tuple[int, int, int]] = set()

    if traded & zero_trade:
        contradictory.update(traded & zero_trade)

    current = jdate(*start)
    final = jdate(*end)
    while current <= final:
        key = (current.year, current.month, current.day)
        status = calendar.classify(*key)
        has_price = key in traded
        has_zero_trade = key in zero_trade

        if status in {CalendarStatus.WEEKLY_CLOSED, CalendarStatus.CONFIRMED_EXCHANGE_CLOSED}:
            if has_price or has_zero_trade:
                contradictory.add(key)
            else:
                known_non_session.add(key)
        elif status == CalendarStatus.INVALID_DATE:
            contradictory.add(key)
        elif has_price:
            # An actual price row is direct evidence of trading, even if the
            # annual closure register has not yet been fully reviewed.
            pass
        elif has_zero_trade:
            classification = calendar.classify_explicit_zero_trade(*key)
            if classification == "CONFIRMED_NO_TRADE":
                confirmed_no_trade.add(key)
            else:
                unresolved.add(key)
        else:
            # No row never proves no-trade, including on an otherwise expected
            # exchange session.
            unresolved.add(key)
        current += timedelta(days=1)

    return SymbolCalendarCoverage(
        complete=not unresolved and not contradictory,
        confirmed_no_trade_dates=tuple(sorted(confirmed_no_trade)),
        known_non_session_dates=tuple(sorted(known_non_session)),
        unresolved_dates=tuple(sorted(unresolved)),
        contradictory_dates=tuple(sorted(contradictory)),
    )
