from __future__ import annotations

from fastapi import FastAPI

from src.api.routes.auth import router as auth_router
from src.api.routes.companies import router as companies_router
from src.api.routes.shares import router as shares_router
from src.api.routes.users import router as users_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Analyzer API",
        version="1.0.0",
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
    )

    @app.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(auth_router, prefix="/api/v1")
    app.include_router(companies_router, prefix="/api/v1")
    app.include_router(users_router, prefix="/api/v1")
    app.include_router(shares_router, prefix="/api/v1")
    return app


app = create_app()
