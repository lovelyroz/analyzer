from datetime import date
from decimal import Decimal
from types import SimpleNamespace

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from src.core.database import Base
from src.ingestion.market.acquisition import acquire_industry, extraction_end_date
from src.ingestion.market.provider_adapter import ProviderSymbolResult
from src.models.entity import Company, Industry
from src.models.market import MarketDaily


def _setup():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(
        engine,
        tables=[Industry.__table__, Company.__table__, MarketDaily.__table__],
    )
    session = Session(engine)
    session.add(Industry(
        industry_id=1, industry_code="TEST", industry_name="Test Industry",
    ))
    session.flush()
    session.add_all([
        Company(
            company_id=1, ticker="AAA", company_name="Active",
            industry_id=1, status="ACTIVE", is_active=True,
        ),
        Company(
            company_id=2, ticker="BBB", company_name="Inactive",
            industry_id=1, status="INACTIVE", is_active=False,
        ),
    ])
    session.commit()
    return engine, session


def test_extraction_end_date_uses_two_gregorian_calendar_days():
    assert extraction_end_date(today=date(2026, 12, 26)) == "1405-10-03"


def test_extraction_starts_after_latest_imported_price_and_only_uses_active_symbols():
    engine, session = _setup()
    try:
        session.add(MarketDaily(
            company_id=1, trade_date=None,
            jalali_year=1405, jalali_month=10, jalali_day=2,
            close_price=Decimal("10"), source="CSV_OHLC",
        ))
        session.commit()
        calls = []

        def provider(ticker, start_date, end_date):
            assert not session.in_transaction()
            calls.append((ticker, start_date, end_date))
            return ProviderSymbolResult(
                ticker, "SUCCESS",
                rows=[SimpleNamespace(
                    ticker=ticker, jalali_year=1405, jalali_month=10,
                    jalali_day=3, source_jalali_date="1405-10-03",
                    open_price=None, high_price=None, low_price=None,
                    close_price=Decimal("11"), volume=10, value=Decimal("110"),
                    trade_count=1, source_name=ticker,
                )],
            )

        result = acquire_industry(
            session, 1, initial_start_date="1405-01-01",
            provider=provider, today=date(2026, 12, 26),
        )

        assert result.start_date == "1405-10-03"
        assert result.end_date == "1405-10-03"
        assert result.symbols_expected == 1
        assert result.symbols_resolved == 1
        assert result.extraction_status == "COMPLETED"
        assert result.persistence_status == "NOT_ATTEMPTED"
        assert calls == [("AAA", "1405-10-03", "1405-10-03")]
        assert session.query(MarketDaily).count() == 1
        assert len(session.new) == 0
        assert len(session.dirty) == 0
    finally:
        session.close()
        engine.dispose()


def test_extraction_does_not_advance_progress_when_csv_is_not_imported():
    engine, session = _setup()
    try:
        calls = []

        def provider(ticker, start_date, end_date):
            calls.append((ticker, start_date, end_date))
            return ProviderSymbolResult(ticker, "PROVIDER_ERROR", detail="timeout")

        first = acquire_industry(
            session, 1, initial_start_date="1405-01-01",
            provider=provider, today=date(2026, 12, 26),
        )
        second = acquire_industry(
            session, 1, initial_start_date="1405-01-01",
            provider=provider, today=date(2026, 12, 26),
        )
        assert first.extraction_status == "FAILED"
        assert second.extraction_status == "FAILED"
        assert calls == [
            ("AAA", "1405-01-01", "1405-10-03"),
            ("AAA", "1405-01-01", "1405-10-03"),
        ]
        assert session.query(MarketDaily).count() == 0
    finally:
        session.close()
        engine.dispose()


def test_up_to_date_symbol_is_skipped_based_on_imported_price_date():
    engine, session = _setup()
    try:
        session.add(MarketDaily(
            company_id=1, trade_date=None,
            jalali_year=1405, jalali_month=10, jalali_day=5,
            close_price=Decimal("10"), source="CSV_OHLC",
        ))
        session.commit()

        def provider(*args, **kwargs):
            raise AssertionError("up-to-date symbol must not be fetched")

        result = acquire_industry(
            session, 1, initial_start_date="1405-01-01",
            provider=provider, today=date(2026, 12, 26),
        )
        assert result.symbols_expected == 1
        assert result.symbols_resolved == 1
        assert result.extraction_status == "COMPLETED"
        assert result.symbols[0].status == "UP_TO_DATE"
    finally:
        session.close()
        engine.dispose()
