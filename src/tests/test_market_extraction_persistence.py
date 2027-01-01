from dataclasses import replace
from datetime import date
from decimal import Decimal

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from src.core.database import Base
from src.ingestion.market.acquisition import IndustryAcquisition, SymbolAcquisition
from src.ingestion.market.adapter import OhlcRow
from src.ingestion.market.persistence import persist_industry_acquisition
from src.ingestion.market.export import record_industry_csv_export, finalize_industry_csv_export
from src.ingestion.market.tsetmc_provider import StrictSymbolResult
from src.models.entity import Company, Industry
from src.models.market import MarketDaily
from src.models.market_extraction import (
    MarketExtractionReviewItem,
    MarketExtractionRun,
    MarketExtractionSymbolResult,
    MarketIndustryExtractionState,
    MarketSymbolExtractionState,
)


TABLES = [
    Industry.__table__, Company.__table__, MarketDaily.__table__,
    MarketIndustryExtractionState.__table__, MarketSymbolExtractionState.__table__,
    MarketExtractionRun.__table__, MarketExtractionSymbolResult.__table__,
    MarketExtractionReviewItem.__table__,
]


def _row(ticker, day):
    return OhlcRow(
        ticker=ticker, jalali_year=1405, jalali_month=10, jalali_day=day,
        open_price=Decimal("10"), high_price=Decimal("12"),
        low_price=Decimal("9"), close_price=Decimal("11"),
        adjusted_close=None, volume=100, value=Decimal("1100"),
        trade_count=5, line_no=day,
        source_jalali_date=f"1405-10-{day:02}",
    )


def _setup():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine, tables=TABLES)
    session = Session(engine)
    session.add(Industry(industry_id=1, industry_code="TEST", industry_name="Test"))
    session.add_all([
        Company(company_id=1, ticker="AAA", company_name="A", industry_id=1,
                status="ACTIVE", is_active=True),
        Company(company_id=2, ticker="BBB", company_name="B", industry_id=1,
                status="ACTIVE", is_active=True),
    ])
    session.commit()
    return engine, session


def _symbol(company_id, ticker, status, rows=(), detail=None):
    provider = StrictSymbolResult(ticker, "SUCCESS", list(rows)) if status == "RESOLVED" else (
        StrictSymbolResult(ticker, status, detail=detail)
        if status != "UP_TO_DATE" else None
    )
    return SymbolAcquisition(
        company_id=company_id, ticker=ticker,
        start_date="1405-10-01", end_date="1405-10-03",
        status=status, provider_result=provider, detail=detail,
    )


def _outcome(symbols, *, expected, resolved, extraction_status):
    return IndustryAcquisition(
        industry_id=1, start_date="1405-10-01", end_date="1405-10-03",
        symbols_expected=expected, symbols_resolved=resolved,
        extraction_status=extraction_status, persistence_status="NOT_ATTEMPTED",
        symbols=tuple(symbols),
    )


def test_success_persists_prices_symbol_progress_and_industry_watermark_atomically():
    engine, session = _setup()
    try:
        outcome = _outcome([
            _symbol(1, "AAA", "RESOLVED", [_row("AAA", 1), _row("AAA", 2)]),
            _symbol(2, "BBB", "RESOLVED", [_row("BBB", 1)]),
        ], expected=2, resolved=2, extraction_status="COMPLETED")

        result = persist_industry_acquisition(session, outcome)

        assert result["persistence_status"] == "COMPLETED"
        assert result["rows_inserted"] == 3
        assert result["industry_watermark_advanced"] is True
        assert session.query(MarketDaily).count() == 3
        assert session.query(MarketSymbolExtractionState).count() == 2
        watermark = session.get(MarketIndustryExtractionState, 1)
        assert (watermark.watermark_year, watermark.watermark_month, watermark.watermark_day) == (1405, 10, 3)
        assert session.query(MarketExtractionRun).one().rows_inserted == 3
    finally:
        session.close()
        engine.dispose()


def test_64_bit_market_volume_is_persisted_without_truncation():
    engine, session = _setup()
    try:
        large_volume = 18_021_354_842
        outcome = _outcome([
            _symbol(1, "AAA", "RESOLVED", [
                replace(_row("AAA", 1), volume=large_volume)
            ]),
        ], expected=1, resolved=1, extraction_status="COMPLETED")

        result = persist_industry_acquisition(session, outcome)

        stored = session.query(MarketDaily).one()
        assert result["persistence_status"] == "COMPLETED"
        assert result["rows_inserted"] == 1
        assert stored.volume == large_volume
    finally:
        session.close()
        engine.dispose()


def test_volume_above_signed_64_bit_range_is_rejected_with_audit_detail():
    engine, session = _setup()
    try:
        invalid_volume = 9_223_372_036_854_775_808
        outcome = _outcome([
            _symbol(1, "AAA", "RESOLVED", [
                replace(_row("AAA", 1), volume=invalid_volume)
            ]),
        ], expected=1, resolved=1, extraction_status="COMPLETED")

        result = persist_industry_acquisition(session, outcome)

        audit = session.query(MarketExtractionSymbolResult).one()
        assert result["persistence_status"] == "REJECTED_INVALID"
        assert result["rows_inserted"] == 0
        assert session.query(MarketDaily).count() == 0
        assert f"volume=INVALID;value={invalid_volume}" in audit.detail
    finally:
        session.close()
        engine.dispose()


def test_explicit_zero_trade_dates_are_audited_without_creating_market_rows():
    import json

    engine, session = _setup()
    try:
        provider = StrictSymbolResult(
            "AAA", "SUCCESS", rows=[],
            zero_trade_observations=[(1405, 10, 2), (1405, 10, 3)],
        )
        symbol = SymbolAcquisition(
            company_id=1, ticker="AAA",
            start_date="1405-10-01", end_date="1405-10-03",
            status="RESOLVED", provider_result=provider,
        )
        outcome = _outcome([symbol], expected=1, resolved=1, extraction_status="COMPLETED")

        result = persist_industry_acquisition(session, outcome)

        audit = session.query(MarketExtractionSymbolResult).one()
        assert json.loads(audit.zero_trade_observations_json) == [[1405, 10, 2], [1405, 10, 3]]
        assert session.query(MarketDaily).count() == 0
        assert result["persistence_status"] == "COMPLETED"
        assert result["industry_watermark_advanced"] is True
    finally:
        session.close()
        engine.dispose()


def test_partial_extraction_persists_only_resolved_symbol_and_keeps_review_open():
    engine, session = _setup()
    try:
        outcome = _outcome([
            _symbol(1, "AAA", "RESOLVED", [_row("AAA", 1)]),
            _symbol(2, "BBB", "PROVIDER_ERROR", detail="timeout"),
        ], expected=2, resolved=1, extraction_status="PARTIAL")

        result = persist_industry_acquisition(session, outcome)

        assert result["persistence_status"] == "PARTIAL"
        assert result["rows_inserted"] == 1
        assert result["industry_watermark_advanced"] is False
        assert session.query(MarketDaily).count() == 1
        assert session.get(MarketSymbolExtractionState, 1) is not None
        assert session.get(MarketSymbolExtractionState, 2) is None
        assert session.get(MarketIndustryExtractionState, 1) is None
        review = session.query(MarketExtractionReviewItem).one()
        assert review.status == "OPEN"
        blocked = session.query(MarketExtractionSymbolResult).filter_by(company_id=2).one()
        assert blocked.persistence_status == "BLOCKED_EXTRACTION"
    finally:
        session.close()
        engine.dispose()


def test_one_existing_duplicate_rejects_entire_batch_without_advancing_state():
    engine, session = _setup()
    try:
        session.add(MarketDaily(
            company_id=1, trade_date=None, jalali_year=1405, jalali_month=10,
            jalali_day=1, close_price=Decimal("10"), source="EXISTING",
        ))
        session.commit()
        outcome = _outcome([
            _symbol(1, "AAA", "RESOLVED", [_row("AAA", 1), _row("AAA", 2)]),
            _symbol(2, "BBB", "RESOLVED", [_row("BBB", 1)]),
        ], expected=2, resolved=2, extraction_status="COMPLETED")

        result = persist_industry_acquisition(session, outcome)

        assert result["persistence_status"] == "REJECTED_DUPLICATE"
        assert result["rows_inserted"] == 0
        assert result["rows_duplicated"] == 1
        assert result["industry_watermark_advanced"] is False
        assert session.query(MarketDaily).count() == 1
        assert session.query(MarketSymbolExtractionState).count() == 0
        assert session.get(MarketIndustryExtractionState, 1) is None
        audit = session.query(MarketExtractionRun).one()
        assert audit.persistence_status == "REJECTED_DUPLICATE"
        assert audit.rows_inserted == 0
    finally:
        session.close()
        engine.dispose()


def test_duplicate_inside_candidate_batch_rejects_all_rows():
    engine, session = _setup()
    try:
        outcome = _outcome([
            _symbol(1, "AAA", "RESOLVED", [_row("AAA", 1), _row("AAA", 1)]),
            _symbol(2, "BBB", "RESOLVED", [_row("BBB", 2)]),
        ], expected=2, resolved=2, extraction_status="COMPLETED")

        result = persist_industry_acquisition(session, outcome)

        assert result["persistence_status"] == "REJECTED_DUPLICATE"
        assert result["rows_inserted"] == 0
        assert session.query(MarketDaily).count() == 0
        assert session.query(MarketSymbolExtractionState).count() == 0
    finally:
        session.close()
        engine.dispose()


def test_up_to_date_symbol_never_regresses_existing_symbol_or_industry_watermarks():
    from src.models.market_extraction import MarketIndustryExtractionState

    engine, session = _setup()
    try:
        session.add(MarketSymbolExtractionState(
            company_id=1, industry_id=1,
            resolved_year=1405, resolved_month=10, resolved_day=10,
            last_price_year=1405, last_price_month=10, last_price_day=8,
            last_outcome="RESOLVED",
        ))
        session.add(MarketIndustryExtractionState(
            industry_id=1, watermark_year=1405, watermark_month=10,
            watermark_day=8,
        ))
        session.commit()
        outcome = _outcome([
            _symbol(1, "AAA", "UP_TO_DATE"),
        ], expected=1, resolved=1, extraction_status="COMPLETED")

        result = persist_industry_acquisition(session, outcome)

        assert result["persistence_status"] == "COMPLETED"
        assert result["industry_watermark_advanced"] is False
        symbol_state = session.get(MarketSymbolExtractionState, 1)
        assert (symbol_state.resolved_year, symbol_state.resolved_month, symbol_state.resolved_day) == (1405, 10, 10)
        assert (symbol_state.last_price_year, symbol_state.last_price_month, symbol_state.last_price_day) == (1405, 10, 8)
        industry_state = session.get(MarketIndustryExtractionState, 1)
        assert (industry_state.watermark_year, industry_state.watermark_month, industry_state.watermark_day) == (1405, 10, 8)
    finally:
        session.close()
        engine.dispose()



def test_csv_export_audit_never_persists_prices_or_advances_import_progress():
    engine, session = _setup()
    try:
        outcome = _outcome([
            _symbol(1, "AAA", "RESOLVED", [_row("AAA", 1), _row("AAA", 2)]),
            _symbol(2, "BBB", "PROVIDER_ERROR", detail="PROVIDER_UNAVAILABLE"),
        ], expected=2, resolved=1, extraction_status="PARTIAL")
        run_id = record_industry_csv_export(session, outcome)
        run = session.get(MarketExtractionRun, run_id)
        assert run.persistence_status == "CSV_PENDING_SAVE"
        assert run.rows_inserted == 0
        assert run.industry_watermark_advanced is False
        assert session.query(MarketDaily).count() == 0
        assert session.query(MarketSymbolExtractionState).count() == 0
        assert session.get(MarketIndustryExtractionState, 1) is None
        statuses = {row.ticker: row.persistence_status for row in
                    session.query(MarketExtractionSymbolResult).filter_by(run_id=run_id)}
        assert statuses == {"AAA": "CSV_PENDING_SAVE", "BBB": "BLOCKED_EXTRACTION"}
        assert session.query(MarketExtractionReviewItem).one().status == "OPEN"
        finalize_industry_csv_export(session, run_id, saved=True)
        assert session.get(MarketExtractionRun, run_id).persistence_status == "CSV_READY"
        resolved = session.query(MarketExtractionSymbolResult).filter_by(ticker="AAA").one()
        assert resolved.persistence_status == "CSV_READY"
    finally:
        session.close()
        engine.dispose()


def test_next_extraction_start_uses_latest_imported_market_daily_per_company():
    import jdatetime
    from src.ingestion.market.acquisition import acquire_industry

    engine, session = _setup()
    try:
        session.add(MarketDaily(
            company_id=1, trade_date=None, jalali_year=1405, jalali_month=10,
            jalali_day=3, close_price=Decimal("11"), source="CSV_IMPORT",
        ))
        session.commit()
        requested = {}

        def provider(ticker, start_date, end_date):
            requested[ticker] = (start_date, end_date)
            return StrictSymbolResult(ticker, "SUCCESS", rows=[])

        outcome = acquire_industry(
            session, 1, initial_start_date="1405-10-01",
            provider=provider, today=jdatetime.date(1405, 10, 10).togregorian(),
        )
        assert requested["AAA"][0] == "1405-10-04"
        assert requested["BBB"][0] == "1405-10-01"
        assert outcome.start_date == "1405-10-01"
        assert session.query(MarketDaily).count() == 1
    finally:
        session.close()
        engine.dispose()
