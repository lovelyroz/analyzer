from __future__ import annotations

import logging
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

        request_id = request.headers.get("X-Request-ID", "").strip()
        if not re.fullmatch(r"[A-Za-z0-9._:-]{1,80}", request_id):
            request_id = uuid.uuid4().hex
        request.state.request_id = request_id
        request_id_token = set_request_id(request_id)
        started = time.perf_counter()
        request_logger.info(
            "api_request_started request_id=%s method=%s path=%s",
            request_id, request.method, request.url.path,
        )
        try:
            response = await call_next(request)
        except Exception as exc:
            duration_ms = (time.perf_counter() - started) * 1000
            frames = traceback.extract_tb(exc.__traceback__)
            safe_traceback = "\\n".join(
                f'  File "{frame.filename}", line {frame.lineno}, in {frame.name}'
                for frame in frames
            )
            request_logger.error(
                "api_request_failed request_id=%s method=%s path=%s exception_type=%s duration_ms=%.1f\\n"
                "Traceback (most recent call last):\\n%s\\n%s: [exception message omitted]",
                request_id, request.method, request.url.path, type(exc).__name__,
                duration_ms, safe_traceback, type(exc).__name__,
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
            "api_request_completed request_id=%s method=%s path=%s status=%s duration_ms=%.1f",
            request_id, request.method, request.url.path, response.status_code, duration_ms,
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
