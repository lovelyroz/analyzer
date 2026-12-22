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
    assert MigrationRunner(engine).upgrade() == 28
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
