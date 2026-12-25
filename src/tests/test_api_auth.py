from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.api.app import create_app
from src.api.dependencies import get_db
from src.authentication import create_initial_admin
from src.migrations.runner import MigrationRunner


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
        session.commit()

    try:
        with TestClient(app) as client:
            yield client
    finally:
        app.dependency_overrides.clear()
        engine.dispose()


def test_health_endpoint_is_available(api_client):
    response = api_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_login_current_principal_and_logout_revoke_bearer_session(api_client):
    login = api_client.post(
        "/api/v1/auth/login",
        json={"username": "root.admin", "password": "a-very-long-password"},
    )
    assert login.status_code == 200
    payload = login.json()
    assert payload["token_type"] == "bearer"
    assert payload["session_token"]
    assert payload["role"] == "ADMIN"

    headers = {"Authorization": f"Bearer {payload['session_token']}"}
    current = api_client.get("/api/v1/auth/me", headers=headers)
    assert current.status_code == 200
    assert current.json() == {
        "user_id": payload["user_id"],
        "username": "root.admin",
        "display_name": "Root Admin",
        "role": "ADMIN",
    }

    logout = api_client.post("/api/v1/auth/logout", headers=headers)
    assert logout.status_code == 200
    assert logout.json() == {"status": "revoked"}

    rejected = api_client.get("/api/v1/auth/me", headers=headers)
    assert rejected.status_code == 401


def test_protected_endpoint_rejects_missing_or_invalid_bearer(api_client):
    missing = api_client.get("/api/v1/auth/me")
    assert missing.status_code == 401
    assert missing.json()["detail"] == "AUTHENTICATION_REQUIRED"

    invalid = api_client.get(
        "/api/v1/auth/me",
        headers={"Authorization": "Bearer not-a-real-session"},
    )
    assert invalid.status_code == 401
    assert invalid.json()["detail"] == "APPLICATION_SESSION_INVALID_OR_EXPIRED"


def test_login_rejects_invalid_credentials(api_client):
    response = api_client.post(
        "/api/v1/auth/login",
        json={"username": "root.admin", "password": "incorrect-password"},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "INVALID_CREDENTIALS"



def test_user_can_update_own_credentials_and_must_login_again(api_client, monkeypatch):
    monkeypatch.setenv("ANALYZER_ENV", "development")
    login = api_client.post(
        "/api/v1/auth/login",
        json={"username": "root.admin", "password": "a-very-long-password"},
    )
    token = login.json()["session_token"]
    headers = {"Authorization": f"Bearer {token}"}
    changed = api_client.put(
        "/api/v1/auth/me/credentials",
        headers=headers,
        json={
            "current_password": "a-very-long-password",
            "new_username": "new.admin",
            "new_password": "4",
        },
    )
    assert changed.status_code == 200
    assert api_client.get("/api/v1/auth/me", headers=headers).status_code == 401
    new_login = api_client.post(
        "/api/v1/auth/login",
        json={"username": "new.admin", "password": "4"},
    )
    assert new_login.status_code == 200


def test_user_can_change_password_without_changing_username(api_client, monkeypatch):
    monkeypatch.setenv("ANALYZER_ENV", "development")
    login = api_client.post(
        "/api/v1/auth/login",
        json={"username": "root.admin", "password": "a-very-long-password"},
    )
    headers = {"Authorization": f"Bearer {login.json()['session_token']}"}
    changed = api_client.put(
        "/api/v1/auth/me/credentials",
        headers=headers,
        json={
            "current_password": "a-very-long-password",
            "new_password": "5",
        },
    )
    assert changed.status_code == 200
    assert api_client.get("/api/v1/auth/me", headers=headers).status_code == 401
    new_login = api_client.post(
        "/api/v1/auth/login",
        json={"username": "root.admin", "password": "5"},
    )
    assert new_login.status_code == 200


def test_production_rejects_one_character_password(api_client, monkeypatch):
    monkeypatch.setenv("ANALYZER_ENV", "production")
    login = api_client.post(
        "/api/v1/auth/login",
        json={"username": "root.admin", "password": "a-very-long-password"},
    )
    headers = {"Authorization": f"Bearer {login.json()['session_token']}"}
    response = api_client.put(
        "/api/v1/auth/me/credentials",
        headers=headers,
        json={
            "current_password": "a-very-long-password",
            "new_username": "root.admin",
            "new_password": "4",
        },
    )
    assert response.status_code == 422
    assert response.json()["detail"] == "PASSWORD_LENGTH_INVALID"
