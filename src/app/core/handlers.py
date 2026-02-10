from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.exceptions import (
    DiscogsAuthError,
    DiscogsNotFound,
    DiscogsRateLimitError,
    DiscogsServiceError,
)


async def discogs_not_found_handler(
    request: Request,
    exc: DiscogsNotFound,
):
    return JSONResponse(
        status_code=404,
        content={"error": "Resource not found on Discogs"},
    )


async def discogs_auth_handler(
    request: Request,
    exc: DiscogsAuthError,
):
    return JSONResponse(
        status_code=502,
        content={"error": "Discogs Authentication failed"},
    )


async def discogs_rate_limit_handler(
    request: Request,
    exc: DiscogsRateLimitError,
):
    return JSONResponse(
        status_code=429,
        content={"error": "Discogs rate limit exceeded"},
    )


async def discogs_service_handler(
    request: Request,
    exc: DiscogsServiceError,
):
    return JSONResponse(
        status_code=502,
        content={"error": "Discogs service error"},
    )
