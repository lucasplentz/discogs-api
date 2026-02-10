import httpx
import respx
from fastapi import status


@respx.mock
def test_catalog_search_sucess(client):
    respx.get("https://api.discogs.com/database/search").mock(
        return_value=httpx.Response(
            200,
            json={"results": [{"id": 1, "title": "Test Release"}]},
        )
    )

    response = client.get("/catalog/search", params={"q": "metal"})

    assert response.status_code == status.HTTP_200_OK
    assert response.json()["results"][0]["title"] == "Test Release"


@respx.mock
def test_catalog_search_not_found(client):
    respx.get("https://api.discogs.com/database/search").mock(return_value=httpx.Response(404))

    response = client.get("/catalog/search", params={"q": "metal"})

    assert response.status_code == 404
    assert "error" in response.json()


@respx.mock
def test_catalog_search_reate_limit(client):
    respx.get("https://api.discogs.com/database/search").mock(return_value=httpx.Response(429))

    response = client.get("/catalog/search", params={"q": "metal"})

    assert response.status_code == 429
    assert response.json()["error"] == "Discogs rate limit exceeded"
