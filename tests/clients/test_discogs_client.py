import httpx
import pytest
import respx

from app.clients.discogs_client import DiscogsClient
from app.core.exceptions import DiscogsNotFound, DiscogsServiceError


@pytest.mark.asyncio
@respx.mock
async def test_request_sucess():
    route = respx.get("https://api.discogs.com/database/search").mock(
        return_value=httpx.Response(200, json={"results": []})
    )

    client = DiscogsClient()

    result = await client._request("GET", "database/search")

    assert result == {"results": []}
    assert route.called


@pytest.mark.asyncio
@respx.mock
async def test_404_raises_not_found():
    respx.get("https://api.discogs.com/database/search").mock(return_value=httpx.Response(404))

    client = DiscogsClient()

    with pytest.raises(DiscogsNotFound):
        await client._request("GET", "database/search")


@pytest.mark.asyncio
@respx.mock
async def test_retry_429_then_sucess():
    route = respx.get("https://api.discogs.com/database/search").mock(
        side_effect=[
            httpx.Response(429),
            httpx.Response(200, json={"ok": True}),
        ]
    )

    client = DiscogsClient()

    result = await client._request("GET", "database/search")

    assert result == {"ok": True}
    assert route.call_count == 2


@pytest.mark.asyncio
@respx.mock
async def test_fail_after_max_retries():
    route = respx.get("https://api.discogs.com/database/search").mock(
        return_value=httpx.Response(503)
    )

    client = DiscogsClient()

    with pytest.raises(DiscogsServiceError):
        await client._request("GET", "database/search")

    assert route.call_count == 4
