from fastapi import FastAPI

from app.api.routers.catalog import router as catalog_router
from app.api.routers.healthy import router as health_router
from app.clients.discogs_client import DiscogsClient
from app.core.exceptions import (
    DiscogsAuthError,
    DiscogsNotFound,
    DiscogsRateLimitError,
    DiscogsServiceError,
)
from app.core.handlers import (
    discogs_auth_handler,
    discogs_not_found_handler,
    discogs_rate_limit_handler,
    discogs_service_handler,
)
from app.core.logging import setup_logging
from app.core.middleware import LoggingMiddleware


def create_app() -> FastAPI:
    setup_logging()

    app = FastAPI(title="Discogs API", version="0.1.0")

    # infra
    app.state.discogs_client = DiscogsClient()

    @app.on_event("shutdown")
    async def shutdown():
        await app.state.discogs_client.aclose()

    # middleware
    app.add_middleware(LoggingMiddleware)

    # handlers
    app.add_exception_handler(DiscogsNotFound, discogs_not_found_handler)
    app.add_exception_handler(DiscogsAuthError, discogs_auth_handler)
    app.add_exception_handler(DiscogsRateLimitError, discogs_rate_limit_handler)
    app.add_exception_handler(DiscogsServiceError, discogs_service_handler)

    # routes
    app.include_router(health_router)
    app.include_router(catalog_router)

    return app


app = create_app()
