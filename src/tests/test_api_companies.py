from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.api.app import create_app
from src.api.dependencies import get_db
from src.authentication import create_initial_admin
from src.migrations.runner import MigrationRunner
from src.models.entity import Industry


@pytest.fixture
def api_client():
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
            session, username="root.admin", display_name="Root Admin",
            password="a-very-long-password",
        )
        if session.scalar(select(Industry).where(Industry.industry_code == "BANK")) is None:
            session.add(Industry(industry_code="BANK", industry_name="بانک"))
        session.commit()

    try:
        with TestClient(app) as client:
            login = client.post(
                "/api/v1/auth/login",
                json={"username": "root.admin", "password": "a-very-long-password"},
            )
            assert login.status_code == 200
            client.headers.update({
                "Authorization": f"Bearer {login.json()['session_token']}"
            })
            yield client
    finally:
        app.dependency_overrides.clear()
        engine.dispose()


def test_industry_and_company_read_endpoints(api_client):
    industries = api_client.get("/api/v1/industries")
    assert industries.status_code == 200
    bank = next(row for row in industries.json() if row["industry_code"] == "BANK")

    companies = api_client.get("/api/v1/companies")
    assert companies.status_code == 200
    assert isinstance(companies.json(), list)
    assert bank["industry_id"] > 0


def test_company_registration_and_fiscal_calendar_round_trip(api_client):
    industry_id = next(
        row["industry_id"] for row in api_client.get("/api/v1/industries").json()
        if row["industry_code"] == "BANK"
    )
    payload = {
        "ticker": "APIBANK",
        "company_name": "API Test Bank",
        "industry_id": industry_id,
        "codal_symbol": "api-bank-codal",
        "national_id": None,
        "fiscal_year_start_month": 1,
        "initial_shares_outstanding": 1000000,
        "initial_share_effective_jalali_date": [1404, 1, 1],
        "software_use_start_jalali_date": [1405, 9, 29],
    }
    created = api_client.post("/api/v1/companies", json=payload)
    assert created.status_code == 201, created.text
    company = created.json()
    assert company["ticker"] == "APIBANK"
    assert company["industry_code"] == "BANK"

    calendar = api_client.get(
        f"/api/v1/companies/{company['company_id']}/fiscal-calendar"
    )
    assert calendar.status_code == 200
    assert calendar.json()["fiscal_year_start_month"] == 1

    changed = api_client.put(
        f"/api/v1/companies/{company['company_id']}/fiscal-calendar",
        json={"fiscal_year_start_month": 7},
    )
    assert changed.status_code == 200
    assert changed.json()["fiscal_year_start_month"] == 7
    assert changed.json()["source_identity"] == "USER_INPUT"


def test_company_registration_rejects_invalid_fiscal_month(api_client):
    industry_id = next(
        row["industry_id"] for row in api_client.get("/api/v1/industries").json()
        if row["industry_code"] == "BANK"
    )
    response = api_client.post("/api/v1/companies", json={
        "ticker": "BADMONTH",
        "company_name": "Invalid Month Bank",
        "industry_id": industry_id,
        "codal_symbol": "bad-month-codal",
        "fiscal_year_start_month": 13,
        "initial_shares_outstanding": 1000,
        "initial_share_effective_jalali_date": [1404, 1, 1],
        "software_use_start_jalali_date": [1405, 9, 29],
    })
    assert response.status_code == 422


def test_company_csv_preview_and_commit_revalidate_exact_bytes_and_bind_actor(api_client):
    source = (
        "ticker,company_name,codal_symbol,national_id,industry_code,"
        "fiscal_year_start_month,initial_shares_outstanding,"
        "initial_share_effective_jalali_date,software_use_start_jalali_date,recorded_by\n"
        "CSVAPI,CSV API Bank,csv-api-codal,,BANK,1,1000,1404/01/01,1404/01/01,forged-actor\n"
    )
    preview = api_client.post("/api/v1/companies/csv/preview", json={"source": source})
    assert preview.status_code == 200, preview.text
    assert preview.json()["can_import"] is True

    changed = api_client.post("/api/v1/companies/csv/commit", json={
        "source": source + "\n",
        "source_sha256": preview.json()["source_sha256"],
    })
    assert changed.status_code == 409
    assert changed.json()["detail"] == "COMPANY_CSV_SOURCE_CHANGED"

    committed = api_client.post("/api/v1/companies/csv/commit", json={
        "source": source,
        "source_sha256": preview.json()["source_sha256"],
    })
    assert committed.status_code == 200, committed.text
    company_id = committed.json()["company_ids"][0]
    history = api_client.get(f"/api/v1/companies/{company_id}/share-history")
    assert history.status_code == 200
    assert history.json()[0]["recorded_by"] == "user:1:root.admin"


def test_company_can_be_reactivated_without_changing_its_identity(api_client):
    company_id = _create_company(api_client, ticker="REACTIVATE")
    deactivated = api_client.post(f"/api/v1/companies/{company_id}/deactivate")
    assert deactivated.status_code == 200, deactivated.text
    assert deactivated.json()["is_active"] is False
    assert all(
        row["company_id"] != company_id
        for row in api_client.get("/api/v1/companies").json()
    )

    inactive = api_client.get("/api/v1/companies/inactive")
    assert inactive.status_code == 200
    original = next(row for row in inactive.json() if row["company_id"] == company_id)
    activated = api_client.post(f"/api/v1/companies/{company_id}/activate")
    assert activated.status_code == 200, activated.text
    assert activated.json()["is_active"] is True
    assert activated.json()["ticker"] == original["ticker"]
    assert activated.json()["company_name"] == original["company_name"]
    assert any(
        row["company_id"] == company_id
        for row in api_client.get("/api/v1/companies").json()
    )

    repeated = api_client.post(f"/api/v1/companies/{company_id}/activate")
    assert repeated.status_code == 409
    assert repeated.json()["detail"] == "COMPANY_ALREADY_ACTIVE"


def test_software_use_start_is_updated_and_read_through_api(api_client):
    company_id = _create_company(api_client, ticker="SOFTSTART")
    updated = api_client.put(
        f"/api/v1/companies/{company_id}/software-use-start",
        json={"start_jalali_date": [1404, 1, 1]},
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["start_jalali_date"] == [1404, 1, 1]
    readback = api_client.get(
        f"/api/v1/companies/{company_id}/software-use-start"
    )
    assert readback.status_code == 200
    assert readback.json()["start_jalali_date"] == [1404, 1, 1]
    changed = api_client.put(
        f"/api/v1/companies/{company_id}/software-use-start",
        json={"start_jalali_date": [1405, 1, 2]},
    )
    assert changed.status_code == 422
    assert changed.json()["detail"] == "COMPANY_SOFTWARE_USE_START_LOCKED"


def _create_company(client, ticker: str) -> int:
    industry_id = next(
        row["industry_id"] for row in client.get("/api/v1/industries").json()
        if row["industry_code"] == "BANK"
    )
    response = client.post("/api/v1/companies", json={
        "ticker": ticker,
        "company_name": "API Test Bank",
        "industry_id": industry_id,
        "codal_symbol": f"{ticker.lower()}-codal",
        "fiscal_year_start_month": 1,
        "initial_shares_outstanding": 1000,
        "initial_share_effective_jalali_date": [1404, 1, 1],
        "software_use_start_jalali_date": [1404, 1, 1],
    })
    assert response.status_code == 201, response.text
    return response.json()["company_id"]
