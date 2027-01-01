from datetime import date

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from src.core.database import Base
from src.ingestion.market.acquisition import acquire_industry, extraction_end_date
from src.ingestion.market.tsetmc_provider import StrictSymbolResult
from src.models.entity import Company, Industry
from src.models.market import MarketDaily
from src.models.market_extraction import (
    MarketIndustryExtractionState,
    MarketSymbolExtractionState,
)


def test_extraction_end_date_uses_two_gregorian_calendar_days():
    assert extraction_end_date(today=date(2026, 12, 26)) == "1405-10-03"


def test_industry_acquisition_uses_imported_market_history_and_only_active_companies():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(
        engine,
        tables=[
            Industry.__table__,
            Company.__table__,
            MarketDaily.__table__,
            MarketIndustryExtractionState.__table__,
            MarketSymbolExtractionState.__table__,
        ],
    )
    calls = []
    with Session(engine) as session:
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
        session.add(MarketIndustryExtractionState(
            industry_id=1, watermark_year=1405, watermark_month=10,
            watermark_day=1,
        ))
        # Extraction-state progress is audit metadata only. The next interval
        # must be derived from the latest actually imported MarketDaily row.
        session.add(MarketSymbolExtractionState(
            company_id=1, industry_id=1,
            resolved_year=1405, resolved_month=10, resolved_day=2,
            last_outcome="RESOLVED",
        ))
        session.add(MarketDaily(
            company_id=1, jalali_year=1405, jalali_month=10, jalali_day=1,
        ))
        session.commit()

        def provider(ticker, start_date, end_date):
            assert not session.in_transaction()
            calls.append((ticker, start_date, end_date))
            return StrictSymbolResult(ticker, "PROVIDER_ERROR", detail="test timeout")

        result = acquire_industry(
            session,
            1,
            initial_start_date="1405-01-01",
            provider=provider,
            today=date(2026, 12, 26),
        )

        assert result.start_date == "1405-10-02"
        assert result.end_date == "1405-10-03"
        assert result.symbols_expected == 1
        assert result.symbols_resolved == 0
        assert result.extraction_status == "FAILED"
        assert result.persistence_status == "NOT_ATTEMPTED"
        assert len(result.symbols) == 1
        assert result.symbols[0].status == "PROVIDER_ERROR"
        assert calls == [("AAA", "1405-10-03", "1405-10-03")]
        assert len(session.dirty) == 0
        assert len(session.new) == 0

    engine.dispose()


def test_successful_provider_interval_does_not_require_calendar_day_coverage():
    from types import SimpleNamespace

    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(
        engine,
        tables=[
            Industry.__table__, Company.__table__,
            MarketDaily.__table__,
            MarketIndustryExtractionState.__table__,
            MarketSymbolExtractionState.__table__,
        ],
    )
    with Session(engine) as session:
        session.add(Industry(
            industry_id=1, industry_code="TEST", industry_name="Test Industry",
        ))
        session.flush()
        session.add(Company(
            company_id=1, ticker="AAA", company_name="Active",
            industry_id=1, status="ACTIVE", is_active=True,
        ))
        session.commit()

        def provider(ticker, start_date, end_date):
            assert start_date == "1405-10-01"
            assert end_date == "1405-10-07"
            # A valid provider response may contain only actual price dates.
            # Missing calendar dates are not interpreted or required.
            return StrictSymbolResult(
                ticker, "SUCCESS",
                rows=[SimpleNamespace(
                    jalali_year=1405, jalali_month=10, jalali_day=1,
                )],
            )

        result = acquire_industry(
            session, 1, initial_start_date="1405-10-01",
            provider=provider, today=date(2026, 12, 30),
        )
        assert result.extraction_status == "COMPLETED"
        assert result.symbols_resolved == 1
        assert result.symbols[0].status == "RESOLVED"

    engine.dispose()


def test_industry_acquisition_does_not_call_provider_when_symbol_is_up_to_date():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(
        engine,
        tables=[
            Industry.__table__,
            Company.__table__,
            MarketDaily.__table__,
            MarketIndustryExtractionState.__table__,
            MarketSymbolExtractionState.__table__,
        ],
    )
    with Session(engine) as session:
        session.add(Industry(
            industry_id=1, industry_code="TEST", industry_name="Test Industry",
        ))
        session.flush()
        session.add(Company(
            company_id=1, ticker="AAA", company_name="Active",
            industry_id=1, status="ACTIVE", is_active=True,
        ))
        # A watermark alone must not suppress acquisition. Only imported
        # MarketDaily history proves that this symbol is up to date.
        session.add(MarketIndustryExtractionState(
            industry_id=1, watermark_year=1405, watermark_month=10,
            watermark_day=3,
        ))
        session.add(MarketDaily(
            company_id=1, jalali_year=1405, jalali_month=10, jalali_day=3,
        ))
        session.commit()

        def provider(*args, **kwargs):
            raise AssertionError("up-to-date symbol must not be fetched")

        result = acquire_industry(
            session,
            1,
            initial_start_date="1405-01-01",
            provider=provider,
            today=date(2026, 12, 26),
        )
        assert result.symbols_expected == 1
        assert result.symbols_resolved == 1
        assert result.extraction_status == "COMPLETED"
        assert result.symbols[0].status == "UP_TO_DATE"

    engine.dispose()



def test_provider_exception_is_safely_converted_to_provider_error():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(
        engine,
        tables=[
            Industry.__table__, Company.__table__,
            MarketDaily.__table__,
            MarketIndustryExtractionState.__table__,
            MarketSymbolExtractionState.__table__,
        ],
    )
    with Session(engine) as session:
        session.add(Industry(
            industry_id=1, industry_code="TEST", industry_name="Test Industry",
        ))
        session.flush()
        session.add(Company(
            company_id=1, ticker="AAA", company_name="Active",
            industry_id=1, status="ACTIVE", is_active=True,
        ))
        session.commit()

        def provider(*args, **kwargs):
            raise TimeoutError("sensitive provider detail")

        result = acquire_industry(
            session, 1, initial_start_date="1405-10-01",
            provider=provider, today=date(2026, 12, 30),
        )
        assert result.extraction_status == "FAILED"
        assert result.symbols[0].status == "PROVIDER_ERROR"
        assert result.symbols[0].detail == "PROVIDER_CALL_RAISED:TimeoutError"
        assert "sensitive provider detail" not in result.symbols[0].detail

    engine.dispose()
