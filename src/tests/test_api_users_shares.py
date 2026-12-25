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
    assert MigrationRunner(engine).upgrade() == 29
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
            session,
            username="root.admin",
            display_name="Root Admin",
            password="a-very-long-password",
        )
        if session.scalar(
            select(Industry).where(Industry.industry_code == "BANK")
        ) is None:
            session.add(Industry(industry_code="BANK", industry_name="بانک"))
        session.commit()

    try:
        with TestClient(app) as client:
            login = client.post(
                "/api/v1/auth/login",
                json={
                    "username": "root.admin",
                    "password": "a-very-long-password",
                },
            )
            assert login.status_code == 200
            client.headers.update({
                "Authorization": f"Bearer {login.json()['session_token']}"
            })
            yield client
    finally:
        app.dependency_overrides.clear()
        engine.dispose()


def _register_company(client: TestClient) -> int:
    industries = client.get("/api/v1/industries")
    assert industries.status_code == 200
    industry_id = next(
        row["industry_id"]
        for row in industries.json()
        if row["industry_code"] == "BANK"
    )
    response = client.post("/api/v1/companies", json={
        "ticker": "SHAREAPI",
        "company_name": "Share API Test Bank",
        "industry_id": industry_id,
        "codal_symbol": "share-api-codal",
        "fiscal_year_start_month": 1,
        "initial_shares_outstanding": 1000000,
        "initial_share_effective_jalali_date": [1404, 1, 1],
        "software_use_start_jalali_date": [1405, 9, 29],
    })
    assert response.status_code == 201, response.text
    return response.json()["company_id"]


def test_admin_can_list_users_and_create_user_without_exposing_credentials(api_client):
    listed = api_client.get("/api/v1/users")
    assert listed.status_code == 200
    assert len(listed.json()) == 1
    assert listed.json()[0]["username"] == "root.admin"
    assert "password_hash" not in listed.json()[0]
    assert "password_salt" not in listed.json()[0]

    created = api_client.post("/api/v1/users", json={
        "username": "market.op",
        "display_name": "Market Operator",
        "password": "another-long-password",
        "role": "MARKET_APPROVER",
    })
    assert created.status_code == 201, created.text
    assert created.json()["username"] == "market.op"
    assert created.json()["role"] == "MARKET_APPROVER"
    assert "password_hash" not in created.json()


def test_user_creation_rejects_invalid_role_and_short_password(api_client):
    invalid_role = api_client.post("/api/v1/users", json={
        "username": "invalid.role",
        "display_name": "Invalid Role",
        "password": "another-long-password",
        "role": "SUPERUSER",
    })
    assert invalid_role.status_code == 422

    short_password = api_client.post("/api/v1/users", json={
        "username": "short.pass",
        "display_name": "Short Password",
        "password": "short",
        "role": "VIEWER",
    })
    assert short_password.status_code == 422


def test_share_history_read_and_append_only_correction_flow(api_client):
    company_id = _register_company(api_client)
    base_path = f"/api/v1/companies/{company_id}/share-history"

    initial = api_client.get(base_path)
    assert initial.status_code == 200
    assert len(initial.json()) == 1
    original = initial.json()[0]
    assert original["shares_outstanding"] == 1000000
    assert original["effective_jalali_date"] == [1404, 1, 1]

    correction = api_client.post(base_path, json={
        "shares_outstanding": 1200000,
        "effective_jalali_date": [1404, 1, 1],
        "change_reason": "Corrected initial share count",
        "supersedes_observation_id": original["share_observation_id"],
    })
    assert correction.status_code == 201, correction.text
    corrected = correction.json()
    assert corrected["shares_outstanding"] == 1200000
    assert corrected["supersedes_observation_id"] == original["share_observation_id"]
    assert corrected["recorded_by"] == "user:1:root.admin"

    history = api_client.get(base_path)
    assert history.status_code == 200
    assert [row["shares_outstanding"] for row in history.json()] == [
        1000000, 1200000
    ]


def test_share_history_rejects_unqualified_duplicate_and_invalid_date(api_client):
    company_id = _register_company(api_client)
    base_path = f"/api/v1/companies/{company_id}/share-history"

    duplicate = api_client.post(base_path, json={
        "shares_outstanding": 1100000,
        "effective_jalali_date": [1404, 1, 1],
        "change_reason": "Attempt duplicate effective date",
    })
    assert duplicate.status_code == 409
    assert duplicate.json()["detail"] == "SHARE_OBSERVATION_EXISTS_CORRECTION_REQUIRED"

    invalid_date = api_client.post(base_path, json={
        "shares_outstanding": 1100000,
        "effective_jalali_date": [1404, 13, 1],
        "change_reason": "Invalid date",
    })
    assert invalid_date.status_code == 422
    assert invalid_date.json()["detail"] == "SHARE_EFFECTIVE_DATE_INVALID"


def test_share_correction_rejects_different_effective_date_with_conflict(api_client):
    company_id = _register_company(api_client)
    base_path = f"/api/v1/companies/{company_id}/share-history"
    original = api_client.get(base_path).json()[0]

    mismatch = api_client.post(base_path, json={
        "shares_outstanding": 1200000,
        "effective_jalali_date": [1404, 2, 1],
        "change_reason": "Wrong date correction attempt",
        "supersedes_observation_id": original["share_observation_id"],
    })

    assert mismatch.status_code == 409
    assert mismatch.json()["detail"] == "SHARE_SUPERSESSION_IDENTITY_MISMATCH"


def test_share_observation_can_be_voided_with_audit_and_replaced(api_client):
    company_id = _register_company(api_client)
    base_path = f"/api/v1/companies/{company_id}/share-history"
    original = api_client.get(base_path).json()[0]

    voided = api_client.post(
        f"{base_path}/{original['share_observation_id']}/void",
        json={"reason": "Wrong source document"},
    )
    assert voided.status_code == 200, voided.text
    assert voided.json()["voided_by"] == "user:1:root.admin"
    assert voided.json()["void_reason"] == "Wrong source document"
    assert voided.json()["voided_at_utc"]

    repeated = api_client.post(
        f"{base_path}/{original['share_observation_id']}/void",
        json={"reason": "Repeated void"},
    )
    assert repeated.status_code == 409
    assert repeated.json()["detail"] == "SHARE_OBSERVATION_ALREADY_VOIDED"

    replacement = api_client.post(base_path, json={
        "shares_outstanding": 1100000,
        "effective_jalali_date": [1404, 1, 1],
        "change_reason": "Replacement after void",
        "supersedes_observation_id": original["share_observation_id"],
    })
    assert replacement.status_code == 201, replacement.text
    history = api_client.get(base_path).json()
    assert len(history) == 2
    assert history[0]["voided_at_utc"]
    assert history[1]["voided_at_utc"] is None


def test_viewer_cannot_manage_users_or_share_history(api_client):
    created = api_client.post("/api/v1/users", json={
        "username": "read.only",
        "display_name": "Read Only",
        "password": "read-only-long-password",
        "role": "VIEWER",
    })
    assert created.status_code == 201

    login = api_client.post("/api/v1/auth/login", json={
        "username": "read.only",
        "password": "read-only-long-password",
    })
    assert login.status_code == 200
    viewer_headers = {"Authorization": f"Bearer {login.json()['session_token']}"}

    users = api_client.get("/api/v1/users", headers=viewer_headers)
    assert users.status_code == 403
    assert users.json()["detail"] == "APPLICATION_PERMISSION_DENIED"

    company_id = _register_company(api_client)
    shares = api_client.get(
        f"/api/v1/companies/{company_id}/share-history",
        headers=viewer_headers,
    )
    assert shares.status_code == 403
    assert shares.json()["detail"] == "APPLICATION_PERMISSION_DENIED"



def test_admin_can_edit_and_deactivate_user_without_deleting_history(api_client):
    created = api_client.post("/api/v1/users", json={
        "username": "staff.user",
        "display_name": "Staff User",
        "password": "initial-long-password",
        "role": "VIEWER",
    })
    assert created.status_code == 201, created.text
    user_id = created.json()["user_id"]

    updated = api_client.put(f"/api/v1/users/{user_id}", json={
        "username": "staff.editor",
        "display_name": "Updated Staff",
        "role": "MARKET_APPROVER",
        "new_password": "replacement-long-password",
    })
    assert updated.status_code == 200, updated.text
    assert updated.json()["username"] == "staff.editor"
    assert updated.json()["display_name"] == "Updated Staff"
    assert updated.json()["role"] == "MARKET_APPROVER"
    assert updated.json()["is_active"] is True

    login = api_client.post("/api/v1/auth/login", json={
        "username": "staff.editor",
        "password": "replacement-long-password",
    })
    assert login.status_code == 200

    deactivated = api_client.post(f"/api/v1/users/{user_id}/deactivate")
    assert deactivated.status_code == 200, deactivated.text
    assert deactivated.json()["is_active"] is False
    rejected_login = api_client.post("/api/v1/auth/login", json={
        "username": "staff.editor",
        "password": "replacement-long-password",
    })
    assert rejected_login.status_code == 401
    assert rejected_login.json()["detail"] == "ACCOUNT_INACTIVE"
    listed = api_client.get("/api/v1/users")
    assert any(row["user_id"] == user_id and not row["is_active"] for row in listed.json())


def test_admin_cannot_deactivate_or_demote_last_active_admin(api_client):
    user_id = api_client.get("/api/v1/users").json()[0]["user_id"]
    demoted = api_client.put(f"/api/v1/users/{user_id}", json={
        "username": "root.admin",
        "display_name": "Root Admin",
        "role": "VIEWER",
    })
    assert demoted.status_code == 422
    assert demoted.json()["detail"] == "LAST_ACTIVE_ADMIN_REQUIRED"

    deleted = api_client.post(f"/api/v1/users/{user_id}/deactivate")
    assert deleted.status_code == 409
    assert deleted.json()["detail"] == "CANNOT_DEACTIVATE_CURRENT_USER"
