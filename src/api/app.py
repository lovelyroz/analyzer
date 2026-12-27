from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.api.routes.auth import router as auth_router
from src.api.routes.companies import router as companies_router
from src.api.routes.shares import router as shares_router
from src.api.routes.users import router as users_router
from src.api.routes.ingestion import router as ingestion_router
from src.api.routes.codal import router as codal_router
from src.api.routes.backup import router as backup_router
from src.api.routes.market_extraction import router as market_extraction_router
from src.api.codal_service import CodalDraftStore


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
