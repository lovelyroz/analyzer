from __future__ import annotations

import logging
from pathlib import Path

from fastapi import Depends
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.api.app import create_app
from src.core.logging_config import configure_logging


def _flush_analyzer_handlers() -> None:
    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()


def test_api_request_logs_start_completion_and_correlation_id(tmp_path: Path) -> None:
    path = configure_logging("api_test", log_dir=tmp_path)
    app = create_app()
    with TestClient(app) as client:
        response = client.get("/api/openapi.json", headers={"X-Request-ID": "test-request-42"})

    _flush_analyzer_handlers()
    content = path.read_text(encoding="utf-8")
    assert response.status_code == 200
    assert response.headers["X-Request-ID"] == "test-request-42"
    assert "api_request_started request_id=test-request-42" in content
    assert "api_request_completed request_id=test-request-42" in content


def test_api_request_logs_traceback_without_raw_exception_message(tmp_path: Path) -> None:
    path = configure_logging("api_failure_test", log_dir=tmp_path)
    app = create_app()

    @app.get("/api/test-logging-failure")
    def fail_for_logging_test():
        raise RuntimeError("sensitive-controlled-test-failure password=hunter2")

    with TestClient(app, raise_server_exceptions=False) as client:
        response = client.get("/api/test-logging-failure")

    _flush_analyzer_handlers()
    content = path.read_text(encoding="utf-8")
    assert response.status_code == 500
    assert "api_request_failed" in content
    assert "RuntimeError" in content
    assert "Traceback" in content
    assert "fail_for_logging_test" in content
    assert "sensitive-controlled-test-failure" not in content
    assert "hunter2" not in content
    assert "[exception message omitted]" in content


def test_api_route_failure_log_inherits_request_id_from_middleware(tmp_path: Path) -> None:
    from src.api.operation_logging import log_api_failure

    path = configure_logging("api_route_correlation_test", log_dir=tmp_path)
    app = create_app()

    @app.get("/api/test-route-operation-log")
    def log_route_failure():
        log_api_failure("companies.create", RuntimeError("sensitive-password=private"))
        return {"ok": True}

    with TestClient(app) as client:
        response = client.get(
            "/api/test-route-operation-log",
            headers={"X-Request-ID": "route-correlation-77"},
        )

    _flush_analyzer_handlers()
    content = path.read_text(encoding="utf-8")
    assert response.status_code == 200
    assert "request_id=route-correlation-77" in content
    assert "operation=companies.create" in content
    assert "private" not in content


def test_api_database_session_logs_commit_and_rollback_without_sql_or_values(
    tmp_path: Path, monkeypatch,
) -> None:
    from src.api import dependencies

    path = configure_logging("api_database_test", log_dir=tmp_path)
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    test_session_factory = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    monkeypatch.setattr(dependencies, "SessionLocal", test_session_factory)
    app = create_app()

    @app.post("/api/test-db-commit")
    def commit_probe(session=Depends(dependencies.get_db)):
        session.execute(text("SELECT 1"))
        session.commit()
        return {"ok": True}

    @app.post("/api/test-db-rollback")
    def rollback_probe(session=Depends(dependencies.get_db)):
        session.execute(text("SELECT 1"))
        session.rollback()
        return {"ok": True}

    with TestClient(app) as client:
        committed = client.post("/api/test-db-commit", headers={"X-Request-ID": "db-commit-1"})
        rolled_back = client.post("/api/test-db-rollback", headers={"X-Request-ID": "db-rollback-1"})

    _flush_analyzer_handlers()
    content = path.read_text(encoding="utf-8")
    assert committed.status_code == 200
    assert rolled_back.status_code == 200
    assert "db_transaction_committed request_id=db-commit-1" in content
    assert "db_transaction_rolled_back request_id=db-rollback-1" in content
    assert "db_session_opened request_id=db-commit-1" in content
    assert "db_session_closed request_id=db-rollback-1" in content
    assert "SELECT 1" not in content
