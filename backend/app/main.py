"""FastAPI application entry point.

The `create_app` factory pattern keeps the app construction testable and lets
us swap settings (e.g. for integration tests) without monkey-patching.
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.config import settings
from app.core.logging import setup_logging


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Run startup and shutdown hooks. Sentry init will live here in Phase 9."""
    setup_logging()
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title="Chess Tracker API",
        version="0.1.0",
        description="Backend for the Chess Gamification Progression Tracker",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(api_router, prefix="/api/v1")

    @app.get("/health", tags=["meta"])
    def health() -> dict[str, str]:
        """Liveness probe used by Docker, CI, and uptime checks."""
        return {"status": "ok"}

    return app


app = create_app()
