from src.ingestion.market.calendar import (
    CalendarClosure,
    CalendarStatus,
    CalendarYearCoverage,
    IranExchangeCalendar,
    validate_symbol_calendar_coverage,
)
from types import SimpleNamespace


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


def test_coverage_accepts_explicit_zero_trade_only_on_reviewed_potential_session():
    calendar = IranExchangeCalendar(
        year_coverage={
            1405: CalendarYearCoverage(
                source="owner-reviewed exchange calendar",
                reviewed_on="2026-12-26",
                complete=True,
            )
        }
    )
    provider_result = SimpleNamespace(
        rows=[],
        zero_trade_observations=[(1405, 10, 5)],
    )
    result = validate_symbol_calendar_coverage(
        provider_result, "1405-10-03", "1405-10-05", calendar,
    )
    assert result.complete is True
    assert result.confirmed_no_trade_dates == ((1405, 10, 5),)
    assert result.known_non_session_dates == ((1405, 10, 3), (1405, 10, 4))
    assert result.unresolved_dates == ()


def test_missing_row_on_potential_session_blocks_coverage_even_with_complete_calendar():
    calendar = IranExchangeCalendar(
        year_coverage={
            1405: CalendarYearCoverage(
                source="owner-reviewed exchange calendar",
                reviewed_on="2026-12-26",
                complete=True,
            )
        }
    )
    result = validate_symbol_calendar_coverage(
        SimpleNamespace(rows=[], zero_trade_observations=[]),
        "1405-10-03", "1405-10-05", calendar,
    )
    assert result.complete is False
    assert result.unresolved_dates == ((1405, 10, 5),)


def test_zero_trade_observation_on_unverified_year_stays_unresolved():
    calendar = IranExchangeCalendar()
    result = validate_symbol_calendar_coverage(
        SimpleNamespace(rows=[], zero_trade_observations=[(1405, 10, 5)]),
        "1405-10-05", "1405-10-05", calendar,
    )
    assert result.complete is False
    assert result.unresolved_dates == ((1405, 10, 5),)
    assert result.confirmed_no_trade_dates == ()


def test_price_row_on_weekly_closure_is_a_provider_calendar_contradiction():
    calendar = IranExchangeCalendar()
    result = validate_symbol_calendar_coverage(
        SimpleNamespace(
            rows=[SimpleNamespace(jalali_year=1405, jalali_month=10, jalali_day=3)],
            zero_trade_observations=[],
        ),
        "1405-10-03", "1405-10-03", calendar,
    )
    assert result.complete is False
    assert result.contradictory_dates == ((1405, 10, 3),)


def test_default_equity_calendar_records_known_partial_1405_closures_only():
    calendar = IranExchangeCalendar.for_equity_market()
    assert calendar.classify(1405, 1, 1) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify(1405, 2, 28) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify(1405, 4, 13) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify(1405, 4, 14) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify(1405, 4, 15) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify(1405, 10, 1) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    # Public holidays from the final national calendar are known closures.
    assert calendar.classify(1405, 3, 6) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify(1405, 4, 3) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    # 1405-08-08 is Thursday, so weekly closure takes classification precedence.
    assert calendar.classify(1405, 8, 8) == CalendarStatus.WEEKLY_CLOSED
    assert calendar.classify(1405, 10, 2) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify(1405, 10, 16) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify(1405, 11, 4) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify(1405, 12, 19) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    assert calendar.classify(1405, 12, 29) == CalendarStatus.CONFIRMED_EXCHANGE_CLOSED
    # The year is not declared complete: ordinary potential sessions remain unresolved.
    assert calendar.classify(1405, 10, 5) == CalendarStatus.CALENDAR_COVERAGE_UNVERIFIED
    assert calendar.classify_explicit_zero_trade(1405, 10, 5) == "UNRESOLVED_CALENDAR_COVERAGE"
