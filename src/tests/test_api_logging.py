from __future__ import annotations

import logging
from pathlib import Path

from fastapi.testclient import TestClient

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


def test_api_request_logs_unhandled_exception_with_traceback(tmp_path: Path) -> None:
    path = configure_logging("api_failure_test", log_dir=tmp_path)
    app = create_app()

    @app.get("/api/test-logging-failure")
    def fail_for_logging_test():
        raise RuntimeError("controlled-test-failure")

    with TestClient(app, raise_server_exceptions=False) as client:
        response = client.get("/api/test-logging-failure")

    _flush_analyzer_handlers()
    content = path.read_text(encoding="utf-8")
    assert response.status_code == 500
    assert "api_request_failed" in content
    assert "RuntimeError" in content
    assert "Traceback" in content
    assert "controlled-test-failure" in content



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
