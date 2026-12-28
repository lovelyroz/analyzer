from __future__ import annotations

import logging
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request

from src.api.routes.auth import router as auth_router
from src.api.routes.companies import router as companies_router
from src.api.routes.shares import router as shares_router
from src.api.routes.users import router as users_router
from src.api.routes.ingestion import router as ingestion_router
from src.api.routes.codal import router as codal_router
from src.api.routes.backup import router as backup_router
from src.api.routes.market_extraction import router as market_extraction_router
from src.api.codal_service import CodalDraftStore


ingestion_request_logger = logging.getLogger("analyzer.ingestion_requests")


def create_app() -> FastAPI:
    draft_store = CodalDraftStore()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.codal_drafts = draft_store
        try:
            yield
        finally:
            draft_store.close()

    app = FastAPI(
        title="Analyzer API",
        version="1.0.0",
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
        lifespan=lifespan,
    )

    @app.middleware("http")
    async def log_ingestion_requests(request: Request, call_next):
        # Log only the route, method, status, duration, and exception class.
        # Never log query strings, headers, request bodies, filenames, or user data.
        if not request.url.path.startswith("/api/v1/ingestion/"):
            return await call_next(request)

        started = time.perf_counter()
        try:
            response = await call_next(request)
        except Exception as exc:
            duration_ms = (time.perf_counter() - started) * 1000
            ingestion_request_logger.error(
                "Ingestion HTTP request raised method=%s path=%s exception_type=%s duration_ms=%.1f",
                request.method,
                request.url.path,
                type(exc).__name__,
                duration_ms,
            )
            raise

        duration_ms = (time.perf_counter() - started) * 1000
        ingestion_request_logger.warning(
            "Ingestion HTTP request completed method=%s path=%s status=%s duration_ms=%.1f",
            request.method,
            request.url.path,
            response.status_code,
            duration_ms,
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
    return app


app = create_app()
