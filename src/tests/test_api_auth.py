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



def test_user_can_change_own_password_and_old_session_is_revoked(api_client):
    login = api_client.post(
        "/api/v1/auth/login",
        json={"username": "root.admin", "password": "a-very-long-password"},
    )
    assert login.status_code == 200
    token = login.json()["session_token"]
    headers = {"Authorization": f"Bearer {token}"}

    rejected = api_client.put(
        "/api/v1/auth/me/credentials",
        headers=headers,
        json={
            "current_password": "wrong-current-password",
            "new_password": "another-very-long-password",
        },
    )
    assert rejected.status_code == 422
    assert rejected.json()["detail"] == "CURRENT_PASSWORD_INVALID"

    changed = api_client.put(
        "/api/v1/auth/me/credentials",
        headers=headers,
        json={
            "current_password": "a-very-long-password",
            "new_password": "another-very-long-password",
        },
    )
    assert changed.status_code == 200
    assert changed.json()["status"] == "credentials_updated_login_again"

    old_session = api_client.get("/api/v1/auth/me", headers=headers)
    assert old_session.status_code == 401

    old_password = api_client.post(
        "/api/v1/auth/login",
        json={"username": "root.admin", "password": "a-very-long-password"},
    )
    assert old_password.status_code == 401

    new_password = api_client.post(
        "/api/v1/auth/login",
        json={"username": "root.admin", "password": "another-very-long-password"},
    )
    assert new_password.status_code == 200


def test_log_diagnostics_requires_admin_and_returns_sanitized_events(api_client, tmp_path, monkeypatch):
    from src.core import log_diagnostics

    monkeypatch.setattr(log_diagnostics, "LOG_DIRECTORY", tmp_path)
    (tmp_path / "api-41001.log").write_text(
        "2026-12-29T10:00:00Z ERROR analyzer.api pid=41001 thread=MainThread api_request_completed request_id=req-99 operation_id=market.ingest status=502 password=top-secret\n"
        "RuntimeError: private-exception-text token=hidden-token\n",
        encoding="utf-8",
    )

    missing = api_client.get("/api/v1/system/logs")
    assert missing.status_code == 401

    admin_login = api_client.post("/api/v1/auth/login", json={
        "username": "root.admin", "password": "a-very-long-password",
    })
    admin_headers = {"Authorization": f"Bearer {admin_login.json()['session_token']}"}
    response = api_client.get(
        "/api/v1/system/logs?component=api&severity=ERROR&operation_id=market.ingest",
        headers=admin_headers,
    )
    assert response.status_code == 200, response.text
    payload = response.json()
    assert payload["count"] == 1
    assert payload["events"][0]["operation_id"] == "market.ingest"
    assert "request_id" not in payload["events"][0]
    assert "req-99" not in response.text
    assert "top-secret" not in response.text
    assert "hidden-token" not in response.text
    assert "private-exception-text" not in response.text

    created = api_client.post("/api/v1/users", headers=admin_headers, json={
        "username": "read.only",
        "display_name": "Read Only",
        "password": "read-only-long-password",
        "role": "VIEWER",
    })
    assert created.status_code == 201
    viewer_login = api_client.post("/api/v1/auth/login", json={
        "username": "read.only", "password": "read-only-long-password",
    })
    viewer_headers = {"Authorization": f"Bearer {viewer_login.json()['session_token']}"}
    forbidden = api_client.get("/api/v1/system/logs", headers=viewer_headers)
    assert forbidden.status_code == 403
    assert forbidden.json()["detail"] == "APPLICATION_PERMISSION_DENIED"
