from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.api.app import create_app
from src.api.dependencies import get_db
from src.authentication import create_initial_admin
from src.ingestion.market.acquisition import IndustryAcquisition, SymbolAcquisition
from src.ingestion.market.tsetmc_provider import StrictSymbolResult
from src.migrations.runner import MigrationRunner
from src.models.entity import Company, Industry
from src.models.market_extraction import MarketExtractionReviewItem, MarketExtractionRun


@pytest.fixture
def extraction_api(monkeypatch):
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    assert MigrationRunner(engine).upgrade() == 30
    factory = sessionmaker(bind=engine, expire_on_commit=False)

    def override_get_db():
        session = factory()
        try:
            yield session
        finally:
            session.close()

    app = create_app()
    app.dependency_overrides[get_db] = override_get_db
    with factory() as session:
        create_initial_admin(
            session, username="extract.admin", display_name="Extraction Admin",
            password="a-very-long-password",
        )
        industry = Industry(industry_code="EXTRACT", industry_name="Extraction Test")
        session.add(industry)
        session.flush()
        session.add(Company(
            ticker="EXTRACT1", company_name="Extraction Company",
            industry_id=industry.industry_id, codal_symbol="extract-codal",
            status="ACTIVE", is_active=True,
        ))
        session.commit()
        industry_id = industry.industry_id

    with TestClient(app) as client:
        login = client.post(
            "/api/v1/auth/login",
            json={"username": "extract.admin", "password": "a-very-long-password"},
        )
        assert login.status_code == 200
        client.headers.update({
            "Authorization": f"Bearer {login.json()['session_token']}"
        })
        yield client, factory, industry_id, monkeypatch

    app.dependency_overrides.clear()
    engine.dispose()


def test_industry_run_persists_audit_and_review_queue_without_live_provider(extraction_api):
    client, factory, industry_id, monkeypatch = extraction_api
    from src.api.routes import market_extraction as route

    def fake_acquire(session, requested_industry_id, *, initial_start_date):
        assert requested_industry_id == industry_id
        assert initial_start_date == "1405-01-01"
        company_id = session.query(Company.company_id).filter_by(ticker="EXTRACT1").scalar()
        return IndustryAcquisition(
            industry_id=industry_id,
            start_date="1405-01-01",
            end_date="1405-01-03",
            symbols_expected=1,
            symbols_resolved=0,
            extraction_status="FAILED",
            persistence_status="NOT_ATTEMPTED",
            symbols=(SymbolAcquisition(
                company_id=company_id,
                ticker="EXTRACT1",
                start_date="1405-01-01",
                end_date="1405-01-03",
                status="PROVIDER_ERROR",
                provider_result=StrictSymbolResult(
                    "EXTRACT1", "PROVIDER_ERROR", detail="TEST_PROVIDER_UNAVAILABLE"
                ),
                detail="TEST_PROVIDER_UNAVAILABLE",
            ),),
        )

    monkeypatch.setattr(route, "acquire_industry", fake_acquire)
    response = client.post(
        f"/api/v1/market-extraction/industries/{industry_id}/run",
        json={"initial_start_date": "1405-01-01"},
    )
    assert response.status_code == 200, response.text
    payload = response.json()
    assert payload["extraction_status"] == "FAILED"
    assert payload["persistence_status"] == "CSV_PENDING_SAVE"
    assert payload["symbols_expected"] == 1
    assert payload["symbols"][0]["classification"] == "PROVIDER_ERROR"
    assert payload["symbols"][0]["persistence_status"] == "BLOCKED_EXTRACTION"
    assert payload["rows_inserted"] == 0
    assert payload["csv_content"].startswith("jdate,ticker,name,open,high,low,close,volume,no,value")
    failed_save = client.post(
        f"/api/v1/market-extraction/runs/{payload['run_id']}/csv-save",
        json={"saved": False},
    )
    assert failed_save.status_code == 200, failed_save.text
    assert failed_save.json()["persistence_status"] == "CSV_SAVE_FAILED"

    queue = client.get("/api/v1/market-extraction/review-queue")
    assert queue.status_code == 200
    assert len(queue.json()) == 1
    assert queue.json()[0]["reason"] == "TEST_PROVIDER_UNAVAILABLE"

    with factory() as session:
        assert session.query(MarketExtractionRun).count() == 1
        assert session.query(MarketExtractionReviewItem).count() == 1


def test_industry_run_exposes_explicit_zero_trade_dates_without_price_rows(extraction_api):
    client, factory, industry_id, monkeypatch = extraction_api
    from src.api.routes import market_extraction as route

    def fake_acquire(session, requested_industry_id, *, initial_start_date):
        company_id = session.query(Company.company_id).filter_by(ticker="EXTRACT1").scalar()
        return IndustryAcquisition(
            industry_id=industry_id,
            start_date="1405-01-01",
            end_date="1405-01-03",
            symbols_expected=1,
            symbols_resolved=1,
            extraction_status="COMPLETED",
            persistence_status="NOT_ATTEMPTED",
            symbols=(SymbolAcquisition(
                company_id=company_id,
                ticker="EXTRACT1",
                start_date="1405-01-01",
                end_date="1405-01-03",
                status="RESOLVED",
                provider_result=StrictSymbolResult(
                    "EXTRACT1", "SUCCESS",
                    zero_trade_observations=[(1405, 1, 2), (1405, 1, 3)],
                ),
            ),),
        )

    monkeypatch.setattr(route, "acquire_industry", fake_acquire)
    response = client.post(
        f"/api/v1/market-extraction/industries/{industry_id}/run",
        json={"initial_start_date": "1405-01-01"},
    )
    assert response.status_code == 200, response.text
    symbol = response.json()["symbols"][0]
    assert symbol["zero_trade_observations"] == [[1405, 1, 2], [1405, 1, 3]]
    assert symbol["rows_downloaded"] == 0
    assert response.json()["rows_inserted"] == 0
    assert response.json()["persistence_status"] == "CSV_PENDING_SAVE"
    assert "jdate,ticker,name,open,high,low,close,volume,no,value" in response.json()["csv_content"]

    with factory() as session:
        from src.models.market import MarketDaily
        assert session.query(MarketDaily).count() == 0


def test_market_extraction_endpoints_require_market_permission(extraction_api):
    client, _factory, industry_id, _monkeypatch = extraction_api
    client.headers.pop("Authorization", None)
    response = client.get("/api/v1/market-extraction/review-queue")
    assert response.status_code == 401


def test_market_extraction_run_rejects_unknown_industry(extraction_api):
    client, _factory, _industry_id, _monkeypatch = extraction_api
    response = client.post(
        "/api/v1/market-extraction/industries/999999/run",
        json={"initial_start_date": "1405-01-01"},
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "INDUSTRY_NOT_FOUND"


def test_successful_industry_extraction_returns_csv_without_writing_market_daily(extraction_api):
    from decimal import Decimal
    from src.ingestion.market.adapter import OhlcRow
    from src.models.market import MarketDaily
    from src.api.routes import market_extraction as route

    client, factory, industry_id, monkeypatch = extraction_api

    def fake_acquire(session, requested_industry_id, *, initial_start_date):
        company_id = session.query(Company.company_id).filter_by(ticker="EXTRACT1").scalar()
        row = OhlcRow(
            ticker="EXTRACT1", jalali_year=1405, jalali_month=1, jalali_day=2,
            open_price=Decimal("10"), high_price=Decimal("12"), low_price=Decimal("9"),
            close_price=Decimal("11"), adjusted_close=None, volume=100,
            value=Decimal("1100"), trade_count=5, line_no=2,
            source_name="Extraction Company", source_jalali_date="1405-01-02",
        )
        return IndustryAcquisition(
            industry_id=industry_id, start_date="1405-01-01", end_date="1405-01-03",
            symbols_expected=1, symbols_resolved=1, extraction_status="COMPLETED",
            persistence_status="NOT_ATTEMPTED",
            symbols=(SymbolAcquisition(
                company_id=company_id, ticker="EXTRACT1",
                start_date="1405-01-01", end_date="1405-01-03", status="RESOLVED",
                provider_result=StrictSymbolResult("EXTRACT1", "SUCCESS", rows=[row]),
            ),),
        )

    monkeypatch.setattr(route, "acquire_industry", fake_acquire)
    response = client.post(
        f"/api/v1/market-extraction/industries/{industry_id}/run",
        json={"initial_start_date": "1405-01-01"},
    )
    assert response.status_code == 200, response.text
    payload = response.json()
    assert payload["persistence_status"] == "CSV_PENDING_SAVE"
    assert payload["rows_downloaded"] == 1
    assert payload["rows_inserted"] == 0
    assert "1405-01-02,EXTRACT1,Extraction Company,10,12,9,11,100,5,1100" in payload["csv_content"]
    finalized = client.post(
        f"/api/v1/market-extraction/runs/{payload['run_id']}/csv-save",
        json={"saved": True},
    )
    assert finalized.status_code == 200, finalized.text
    assert finalized.json()["persistence_status"] == "CSV_READY"
    with factory() as session:
        assert session.query(MarketDaily).count() == 0
