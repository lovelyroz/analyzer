from src.ingestion.market.calendar import (
    CalendarClosure,
    CalendarStatus,
    CalendarYearCoverage,
    IranExchangeCalendar,
)


def test_weekly_closure_is_saturday_wednesday_exchange_weekend():
    calendar = IranExchangeCalendar()
    # 1405/10/03 is Thursday; 1405/10/04 is Friday.
    assert calendar.classify(1405, 10, 3) == CalendarStatus.WEEKLY_CLOSED
    assert calendar.classify(1405, 10, 4) == CalendarStatus.WEEKLY_CLOSED


def test_sourced_exceptional_closure_is_not_a_trading_session():
    calendar = IranExchangeCalendar(
        closures={
            (1405, 10, 1): CalendarClosure(
                reason="Official exchange closure notice",
                source="https://example.test/official-notice",
                source_date="2026-12-21",
            )
        },
        year_coverage={
            1405: CalendarYearCoverage(
                source="reviewed annual exchange calendar",
                reviewed_on="2026-12-26",
                complete=True,
            )
        },
    )
    assert calendar.classify(1405, 10, 1) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify_missing_observation(1405, 10, 1) == "KNOWN_NON_SESSION"


def test_incomplete_annual_calendar_never_confirms_missing_or_zero_trade():
    calendar = IranExchangeCalendar(
        year_coverage={
            1405: CalendarYearCoverage(
                source="time.ir annual calendar; exchange exception coverage not verified",
                reviewed_on="2026-12-26",
                complete=False,
            )
        }
    )
    assert calendar.classify(1405, 10, 5) == CalendarStatus.CALENDAR_COVERAGE_UNVERIFIED
    assert calendar.classify_missing_observation(1405, 10, 5) == "UNRESOLVED_MISSING_OBSERVATION"
    assert calendar.classify_explicit_zero_trade(1405, 10, 5) == "UNRESOLVED_CALENDAR_COVERAGE"


def test_complete_calendar_allows_potential_session_but_missing_row_stays_unresolved():
    calendar = IranExchangeCalendar(
        year_coverage={
            1405: CalendarYearCoverage(
                source="owner-reviewed exchange calendar",
                reviewed_on="2026-12-26",
                complete=True,
            )
        }
    )
    assert calendar.classify(1405, 10, 5) == CalendarStatus.POTENTIAL_SESSION
    assert calendar.classify_explicit_zero_trade(1405, 10, 5) == "CONFIRMED_NO_TRADE"
    assert calendar.classify_missing_observation(1405, 10, 5) == "UNRESOLVED_MISSING_OBSERVATION"


def test_invalid_jalali_date_fails_closed():
    calendar = IranExchangeCalendar()
    assert calendar.classify(1405, 12, 30) == CalendarStatus.INVALID_DATE
