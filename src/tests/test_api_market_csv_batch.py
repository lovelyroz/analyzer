from __future__ import annotations

import pytest
import io
import zipfile
from decimal import Decimal

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.api.app import create_app
from src.api.dependencies import get_db
from src.authentication import create_initial_admin
from src.migrations.runner import MigrationRunner
from src.models.entity import Company, Industry
from src.models.market import MarketDaily


@pytest.fixture
def market_batch_api():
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
            session, username="batch.admin", display_name="Batch Admin",
            password="a-very-long-password",
        )
        industry = Industry(industry_code="BATCH", industry_name="Batch Test")
        session.add(industry)
        session.flush()
        session.add_all([
            Company(
                ticker="AAA", codal_symbol="AAA", company_name="Alpha",
                industry_id=industry.industry_id, status="ACTIVE", is_active=True,
            ),
            Company(
                ticker="BBB", codal_symbol="BBB", company_name="Beta",
                industry_id=industry.industry_id, status="ACTIVE", is_active=True,
            ),
        ])
        session.commit()

    with TestClient(app) as client:
        login = client.post(
            "/api/v1/auth/login",
            json={"username": "batch.admin", "password": "a-very-long-password"},
        )
        assert login.status_code == 200
        client.headers.update({
            "Authorization": f"Bearer {login.json()['session_token']}"
        })
        yield client, factory

    app.dependency_overrides.clear()
    engine.dispose()


def _csv(ticker: str, day: int, close: int = 11) -> bytes:
    return (
        "J-Date,Open,High,Low,Close,Final,Volume,Value,No,Ticker,Name,Market\n"
        f"1405-01-{day:02},10,12,9,{close},,100,{close * 100},5,{ticker},{ticker},Market\n"
    ).encode("utf-8-sig")


def _archive(files: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, content in files.items():
            archive.writestr(name, content)
    return buffer.getvalue()


def _upload(client, files):
    return client.post(
        "/api/v1/ingestion/market-csv-batch?filename=market_price_history_batch.zip",
        content=_archive(files),
        headers={"Content-Type": "application/zip"},
    )


def test_group_import_commits_multiple_files_as_one_batch(market_batch_api):
    client, factory = market_batch_api
    response = _upload(client, {
        "alpha_price_history.csv": _csv("AAA", 1),
        "beta_price_history.csv": _csv("BBB", 2, 12),
    })
    assert response.status_code == 200, response.text
    result = response.json()
    assert result["status"] == "COMPLETED"
    assert result["records_found"] == 2
    assert result["records_inserted"] == 2
    with factory() as session:
        assert session.query(MarketDaily).count() == 2


def test_duplicate_across_files_rejects_the_entire_batch(market_batch_api):
    client, factory = market_batch_api
    response = _upload(client, {
        "alpha_price_history.csv": _csv("AAA", 1),
        "alpha_again_price_history.csv": _csv("AAA", 1, 12),
        "beta_price_history.csv": _csv("BBB", 2),
    })
    assert response.status_code == 200, response.text
    result = response.json()
    assert result["status"] == "FAILED"
    assert result["records_inserted"] == 0
    assert result["records_duplicated"] == 1
    with factory() as session:
        assert session.query(MarketDaily).count() == 0


def test_existing_duplicate_rejects_new_rows_from_other_files_too(market_batch_api):
    client, factory = market_batch_api
    with factory() as session:
        session.add(MarketDaily(
            company_id=1, trade_date=None,
            jalali_year=1405, jalali_month=1, jalali_day=1,
            close_price=Decimal("10"), source="EXISTING",
        ))
        session.commit()

    response = _upload(client, {
        "alpha_price_history.csv": _csv("AAA", 1),
        "beta_price_history.csv": _csv("BBB", 2),
    })
    assert response.status_code == 200, response.text
    result = response.json()
    assert result["status"] == "FAILED"
    assert result["records_inserted"] == 0
    assert result["records_duplicated"] == 1
    with factory() as session:
        assert session.query(MarketDaily).count() == 1


def test_one_invalid_csv_rejects_the_whole_archive_before_persistence(market_batch_api):
    client, factory = market_batch_api
    invalid = b"J-Date,Ticker,Close\nnot-a-date,AAA,not-a-price\n"
    response = _upload(client, {
        "alpha_price_history.csv": _csv("AAA", 1),
        "broken_price_history.csv": invalid,
    })
    assert response.status_code == 422
    with factory() as session:
        assert session.query(MarketDaily).count() == 0
