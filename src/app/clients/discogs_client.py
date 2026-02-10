import asyncio
import random
from typing import Any

import httpx
from fastapi import Request

from app.core.config import settings
from app.core.exceptions import (
    DiscogsAuthError,
    DiscogsNotFound,
    DiscogsRateLimitError,
    DiscogsServiceError,
)

MAX_RETRIES = settings.discogs_retry_attempts
BASE_BACKOFF = settings.discogs_base_backoff  # segundos


class DiscogsClient:
    def __init__(self) -> None:
        timeout = httpx.Timeout(
            connect=5.0,
            read=10.0,
            write=10.0,
            pool=5.0,
        )

        limits = httpx.Limits(
            max_connections=20,
            max_keepalive_connections=10,
        )

        self.client = httpx.AsyncClient(
            base_url=settings.discogs_base_url,
            headers={
                "Authorization": f"Discogs token={settings}",
                "User-Agent": settings.user_agent,
            },
            timeout=timeout,
            limits=limits,
        )

    async def aclose(self) -> None:
        await self.client.aclose()

    async def _request(self, method: str, url: str, **kwargs) -> dict[str, Any]:
        last_exc: Exception | None = None

        for attemp in range(MAX_RETRIES + 1):
            try:
                response = await self.client.request(method, url, **kwargs)
                response.raise_for_status()
                return response.json()

            except httpx.HTTPStatusError as exc:
                status = exc.response.status_code
                last_exc = exc

                if status == 404:
                    raise DiscogsNotFound() from exc

                if status == 401:
                    raise DiscogsAuthError() from exc

                if status in {429, 500, 502, 503, 504}:
                    pass
                else:
                    raise DiscogsRateLimitError() from exc
                
            except httpx.RequestError as exc:
                last_exc = exc

            if attemp < MAX_RETRIES:
                backoff = BASE_BACKOFF * (2**attemp)
                jitter = random.uniform(0, 0.2)

                await asyncio.sleep(backoff + jitter)
                continue
            break

        if isinstance(last_exc, httpx.HTTPStatusError) and last_exc.response.status_code == 429:
            raise DiscogsRateLimitError() from last_exc

        raise DiscogsServiceError() from last_exc

    async def search(self, params: dict):

        return await self._request("GET", "/database/search", params=params)

    async def get_label_releases(
        self,
        label_id: int,
        page: int | None = None,
        per_page: int | None = None,
    ) -> dict:
        params = {
            "page": page,
            "per_page": per_page,
        }

        params = {k: v for k, v in params.items() if v is not None}

        return await self._request(
            "GET",
            f"labels/{label_id}/releases",
            params=params,
        )

    async def get_label(
        self,
        label_id: int,
    ):

        return await self._request(
            "GET",
            f"labels/{label_id}",
        )

    async def get_artist_releases(
        self,
        artist_id: int,
        sort: str | None = None,
        sort_order: str | None = None,
    ) -> dict:
        params = {
            "sort": sort,
            "sort_order": sort_order,
        }

        params = {k: v for k, v in params.items() if v is not None}

        return await self._request("GET", f"artists/{artist_id}/releases", params=params)

    async def get_artist(
        self,
        artist_id: int,
    ):
        return await self._request(
            "GET",
            f"artists/{artist_id}",
        )

    async def get_master_versions_releases(
        self,
        master_id: int,
        page: int | None = None,
        per_page: int | None = None,
        format: str | None = None,
        label: str | None = None,
        released: str | None = None,
        country: str | None = None,
        sort: str | None = None,
        sort_order: str | None = None,
    ) -> dict:
        params = {
            "page": page,
            "per_page": per_page,
            "format": format,
            "label": label,
            "released": released,
            "country": country,
            "sort": sort,
            "sort_order": sort_order,
        }

        params = {k: v for k, v in params.items() if v is not None}

        return await self._request("GET", f"masters/{master_id}/versions", params=params)

    async def get_master(
        self,
        master_id,
    ):
        return await self._request(
            "GET",
            f"masters/{master_id}",
        )

    async def get_release(
        self,
        release_id: int,
        curr_abbr: str | None = None,
    ) -> dict:
        params = {"curr_abbr": curr_abbr}

        params = {k: v for k, v in params.items() if v is not None}

        return await self._request(
            "GET",
            f"releases/{release_id}",
            params=params,
        )

    async def get_release_stats(
        self,
        release_id: int,
    ):
        return await self._request(
            "GET",
            f"releases/{release_id}/stats",
        )


def get_discogs_client(request: Request) -> DiscogsClient:
    return request.app.state.discogs_client
