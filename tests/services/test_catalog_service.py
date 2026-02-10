import pytest

from app.core.exceptions import DiscogsNotFound


@pytest.mark.asyncio
async def test_search_calls_client(service, mock_client):
    mock_client.search.return_value = {"results": [1, 2, 3]}

    result = await service.search("metal")

    assert result == {"results": [1, 2, 3]}
    mock_client.search.assert_awaited_once_with({"q": "metal"})


@pytest.mark.asyncio
async def test_get_release_stats_returns_community(service, mock_client):
    mock_client.get_release.return_value = {"id": 123, "community": {"have": 10, "want": 50}}

    result = await service.get_release_stats(123)

    assert result == {"have": 10, "want": 50}
    mock_client.get_release.assert_awaited_once_with(123)


@pytest.mark.asyncio
async def test_get_release_stats_without_community_returns_detail(service, mock_client):
    mock_client.get_release.return_value = {"id": 123}

    result = await service.get_release_stats(123)
    assert result is None


@pytest.mark.asyncio
async def test_get_release_stats_propagates_error(service, mock_client):
    mock_client.get_release.side_effect = DiscogsNotFound()

    with pytest.raises(DiscogsNotFound):
        await service.get_release_stats(123)
