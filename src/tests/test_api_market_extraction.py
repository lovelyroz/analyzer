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
from src.ingestion.market.provider_adapter import ProviderSymbolResult
from src.migrations.runner import MigrationRunner
from src.models.entity import Company, Industry
from src.models.market import MarketDaily
from src.models.market_extraction import MarketExtractionRun, MarketExtractionReviewItem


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
        company = Company(
            ticker="EXTRACT1", company_name="Extraction Company",
            industry_id=industry.industry_id, codal_symbol="extract-codal",
            status="ACTIVE", is_active=True,
        )
        session.add(company)
        session.commit()
        industry_id = industry.industry_id
        company_id = company.company_id

    with TestClient(app) as client:
        login = client.post(
            "/api/v1/auth/login",
            json={"username": "extract.admin", "password": "a-very-long-password"},
        )
        assert login.status_code == 200
        client.headers.update({
            "Authorization": f"Bearer {login.json()['session_token']}"
        })
        yield client, factory, industry_id, company_id, monkeypatch

    app.dependency_overrides.clear()
    engine.dispose()


def test_industry_csv_export_is_read_only_and_uses_provider_rows(extraction_api):
    client, factory, industry_id, company_id, monkeypatch = extraction_api
    from src.api.routes import market_extraction as route

    def fake_acquire(session, requested_industry_id, *, initial_start_date):
        assert requested_industry_id == industry_id
        assert initial_start_date == "1405-01-01"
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
                provider_result=ProviderSymbolResult(
                    "EXTRACT1", "SUCCESS",
                    rows=[type("Row", (), {
                        "ticker": "EXTRACT1",
                        "jalali_year": 1405, "jalali_month": 1, "jalali_day": 2,
                        "source_jalali_date": "1405-01-02",
                        "open_price": None, "high_price": None, "low_price": None,
                        "close_price": 123, "volume": 10, "value": 1230,
                        "trade_count": 2, "source_name": "Test Company",
                        "source_final": "122", "source_market": "فرابورس",
                    })()],
                ),
            ),),
        )

    monkeypatch.setattr(route, "acquire_industry", fake_acquire)
    response = client.post(
        f"/api/v1/market-extraction/industries/{industry_id}/csv",
        json={"initial_start_date": "1405-01-01"},
    )
    assert response.status_code == 200, response.text
    assert response.headers["content-type"].startswith("text/csv")
    assert response.headers["x-extraction-status"] == "COMPLETED"
    assert response.headers["x-rows-downloaded"] == "1"
    assert b"EXTRACT1" in response.content
    assert b"1405-01-02" in response.content
    assert b"122" in response.content
    assert "فرابورس".encode("utf-8") in response.content

    with factory() as session:
        assert session.query(MarketDaily).count() == 0
        assert session.query(MarketExtractionRun).count() == 0
        assert session.query(MarketExtractionReviewItem).count() == 0


def test_market_extraction_export_requires_market_permission(extraction_api):
    client, _factory, industry_id, _company_id, _monkeypatch = extraction_api
    client.headers.pop("Authorization", None)
    response = client.post(
        f"/api/v1/market-extraction/industries/{industry_id}/csv",
        json={"initial_start_date": "1405-01-01"},
    )
    assert response.status_code == 401


def test_market_extraction_export_rejects_unknown_industry(extraction_api):
    client, _factory, _industry_id, _company_id, _monkeypatch = extraction_api
    response = client.post(
        "/api/v1/market-extraction/industries/999999/csv",
        json={"initial_start_date": "1405-01-01"},
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "INDUSTRY_NOT_FOUND"
