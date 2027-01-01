PS D:\winprojects\analyzer-pr32-test> Get-Content .\src\core\database.py
>> Get-Content .\src\api\app.py
>> Get-Content .\src\api\server.py
from __future__ import annotations

import logging
import os
import re
import weakref

from sqlalchemy import create_engine, event
from sqlalchemy.orm import declarative_base, sessionmaker

# Ù…Ø³ÛŒØ± ÙØ§ÛŒÙ„ Ù¾Ø§ÛŒÚ¯Ø§Ù‡ Ø¯Ø§Ø¯Ù‡ SQLite
DATABASE_URL = "sqlite:///./tehran_stock.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# ÙØ¹Ø§Ù„â€ŒØ³Ø§Ø²ÛŒ Ú©Ù„ÛŒØ¯Ù‡Ø§ÛŒ Ø®Ø§Ø±Ø¬ÛŒ Ø¯Ø± SQLite
@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

_session_logger = logging.getLogger("analyzer.database.session")
_instrumented_session_factories: weakref.WeakSet = weakref.WeakSet()
_REQUEST_ID_RE = re.compile(r"[A-Za-z0-9._:-]{1,80}")
_METHOD_RE = re.compile(r"[A-Z]{1,12}")
def _session_log_context(session) -> tuple[str, str]:
    """Return only allow-listed correlation metadata; never serialize session.info."""
    context = session.info.get("analyzer_logging_context")
    if not isinstance(context, dict):
        return "unavailable", "unavailable"
    request_id, method = context.get("request_id"), context.get("method")
    return (
        request_id if isinstance(request_id, str) and _REQUEST_ID_RE.fullmatch(request_id) else "unavailable",
        method if isinstance(method, str) and _METHOD_RE.fullmatch(method) else "unavailable",
    )

def install_session_transaction_logging(session_factory) -> None:
    """Install safe transaction telemetry once for sessions created by a factory."""
    if session_factory in _instrumented_session_factories:
        return
    def transaction_started(session, transaction, connection) -> None:
        request_id, method = _session_log_context(session)
        _session_logger.info("db_transaction_started request_id=%s method=%s", request_id, method)
    def transaction_committed(session) -> None:
        request_id, method = _session_log_context(session)
        _session_logger.info("db_transaction_committed request_id=%s method=%s", request_id, method)
    def transaction_rolled_back(session) -> None:
        request_id, method = _session_log_context(session)
        _session_logger.warning("db_transaction_rolled_back request_id=%s method=%s", request_id, method)
    event.listen(session_factory, "after_begin", transaction_started)
    event.listen(session_factory, "after_commit", transaction_committed)
    event.listen(session_factory, "after_rollback", transaction_rolled_back)
    _instrumented_session_factories.add(session_factory)

install_session_transaction_logging(SessionLocal)

_database_logger = logging.getLogger("analyzer.database.pool")
_instrumented_engines: weakref.WeakSet = weakref.WeakSet()


def install_database_pool_logging(target_engine) -> None:
    """Install safe SQLAlchemy pool and connection-failure telemetry once per engine."""
    if target_engine in _instrumented_engines:
        return

    def connection_created(dbapi_connection, connection_record) -> None:
        _database_logger.info(
            "db_connection_created pid=%s connection_record=%s",
            os.getpid(), id(connection_record),
        )

    def connection_checked_out(dbapi_connection, connection_record, connection_proxy) -> None:
        _database_logger.info(
            "db_connection_checked_out pid=%s connection_record=%s",
            os.getpid(), id(connection_record),
        )

    def connection_checked_in(dbapi_connection, connection_record) -> None:
        _database_logger.info(
            "db_connection_checked_in pid=%s connection_record=%s",
            os.getpid(), id(connection_record),
        )

    def connection_closed(dbapi_connection, connection_record) -> None:
        _database_logger.info(
            "db_connection_closed pid=%s connection_record=%s",
            os.getpid(), id(connection_record),
        )

    def connection_invalidated(dbapi_connection, connection_record, exception) -> None:
        _database_logger.error(
            "db_connection_invalidated pid=%s connection_record=%s error_type=%s",
            os.getpid(), id(connection_record),
            type(exception).__name__ if exception is not None else "UNAVAILABLE",
        )

    def database_error(exception_context) -> None:
        error = exception_context.original_exception
        _database_logger.error(
            "db_driver_error pid=%s error_type=%s is_disconnect=%s",
            os.getpid(), type(error).__name__ if error is not None else "UNAVAILABLE",
            bool(exception_context.is_disconnect),
        )

    event.listen(target_engine, "connect", connection_created)
    event.listen(target_engine, "checkout", connection_checked_out)
    event.listen(target_engine, "checkin", connection_checked_in)
    event.listen(target_engine, "close", connection_closed)
    event.listen(target_engine, "invalidate", connection_invalidated)
    event.listen(target_engine, "handle_error", database_error)
    _instrumented_engines.add(target_engine)


install_database_pool_logging(engine)


def get_runtime_database_identity(session_factory=SessionLocal) -> dict:
    """Return the SQLite file actually opened by this process and close the probe session."""
    session = session_factory()
    try:
        rows = session.connection().exec_driver_sql("PRAGMA database_list").fetchall()
        databases = [
            {"sequence": int(row[0]), "name": str(row[1]), "file": str(row[2] or "")}
            for row in rows
        ]
        return {
            "pid": os.getpid(),
            "configured_url": engine.url.render_as_string(hide_password=True),
            "databases": databases,
        }
    finally:
        session.close()
from __future__ import annotations

import logging
from pathlib import Path
import re
import time
import traceback
import uuid
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request

from src.api.operation_logging import set_request_id, reset_request_id

from src.api.routes.auth import router as auth_router
from src.api.routes.companies import router as companies_router
from src.api.routes.shares import router as shares_router
from src.api.routes.users import router as users_router
from src.api.routes.ingestion import router as ingestion_router
from src.api.routes.codal import router as codal_router
from src.api.routes.backup import router as backup_router
from src.api.routes.market_extraction import router as market_extraction_router
from src.api.routes.diagnostics import router as diagnostics_router
from src.api.codal_service import CodalDraftStore


request_logger = logging.getLogger("analyzer.api.requests")
_SAFE_TRACEBACK_TOKEN = re.compile(r"[^A-Za-z0-9_.-]+")


def _safe_traceback_token(value: object) -> str:
    if not isinstance(value, str):
        return "unavailable"
    return _SAFE_TRACEBACK_TOKEN.sub("_", value)[:96].strip("._-") or "unavailable"


def create_app() -> FastAPI:
    draft_store = CodalDraftStore()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.codal_drafts = draft_store
        request_logger.info("api_lifespan_started")
        try:
            yield
        finally:
            draft_store.close()
            request_logger.info("api_lifespan_stopped")

    app = FastAPI(
        title="Analyzer API",
        version="1.0.0",
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
        lifespan=lifespan,
    )

    @app.middleware("http")
    async def log_api_requests(request: Request, call_next):
        # Exclude frequent health probes; never log query strings, headers or bodies.
        if request.url.path == "/health" or not request.url.path.startswith("/api/"):
            return await call_next(request)

        # Correlation IDs are generated by the server, never trusted from
        # caller-controlled headers. The generated value is echoed in response.
        request_id = uuid.uuid4().hex
        request.state.request_id = request_id
        request_id_token = set_request_id(request_id)
        started = time.perf_counter()
        request_logger.info(
            "api_request_started request_id=%s method=%s",
            request_id, request.method,
        )
        try:
            response = await call_next(request)
        except Exception as exc:
            duration_ms = (time.perf_counter() - started) * 1000
            frames = traceback.extract_tb(exc.__traceback__)
            safe_traceback = "\n".join(
                f'  File "{_safe_traceback_token(Path(frame.filename).name)}", '
                f'line {frame.lineno}, in {_safe_traceback_token(frame.name)}'
                for frame in frames
            )
            request_logger.error(
                "api_request_failed request_id=%s method=%s exception_type=%s duration_ms=%.1f\n"
                "Traceback (most recent call last):\n%s\n%s: [exception message omitted]",
                request_id, request.method, _safe_traceback_token(type(exc).__name__),
                duration_ms, safe_traceback, _safe_traceback_token(type(exc).__name__),
            )
            raise
        finally:
            reset_request_id(request_id_token)

        duration_ms = (time.perf_counter() - started) * 1000
        response.headers["X-Request-ID"] = request_id
        level = logging.ERROR if response.status_code >= 500 else (
            logging.WARNING if response.status_code >= 400 else logging.INFO
        )
        request_logger.log(
            level,
            "api_request_completed request_id=%s method=%s status=%s duration_ms=%.1f",
            request_id, request.method, response.status_code, duration_ms,
        )
        return response

    @app.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(auth_router, prefix="/api/v1")
    app.include_router(companies_router, prefix="/api/v1")
    app.include_router(users_router, prefix="/api/v1")
    app.include_router(shares_router, prefix="/api/v1")
    app.include_router(ingestion_router, prefix="/api/v1")
    app.include_router(codal_router, prefix="/api/v1")
    app.include_router(backup_router, prefix="/api/v1")
    app.include_router(market_extraction_router, prefix="/api/v1")
    app.include_router(diagnostics_router, prefix="/api/v1")
    return app


app = create_app()
from __future__ import annotations

import argparse

import uvicorn

from src.core.logging_config import configure_logging, install_exception_hooks


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the local Analyzer HTTP API.")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")

    configure_logging("api")
    install_exception_hooks("api")
    import logging
    logging.getLogger("analyzer.api").info("api_starting port=%s", args.port)

    uvicorn.run(
        "src.api.app:app",
        host="127.0.0.1",
        port=args.port,
        log_level="warning",
        access_log=False,
        reload=False,
    )
    logging.getLogger("analyzer.api").info("api_stopped port=%s", args.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())