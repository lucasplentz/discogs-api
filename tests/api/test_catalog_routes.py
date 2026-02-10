import pytest

from app.core.exceptions import DiscogsNotFound


# /catalog/search sucesso
def test_search_sucess(client_mock_service, mock_service):
    mock_service.search.return_value = {"results": [1]}

    response = client_mock_service.get("/catalog/search", params={"q": "metal"})

    assert response.status_code == 200
    assert response.json() == {"results": [1]}
    mock_service.search.assert_awaited_once_with("metal")


# /catalog/search not found
# Se o router transforma None em 404:
@pytest.mark.skip(reason="Lógica não implementada no router")
def test_search_not_found(client_mock_service, mock_service):
    mock_service.search.return_value = None

    response = client_mock_service.get("/catalog/search", params={"q": "metal"})

    assert response.status_code == 404


# /releases/{id}/stats sucesso
def test_release_stats_success(client_mock_service, mock_service):
    mock_service.get_release_stats.return_value = {
        "have": 10,
        "want": 20,
        "rating": {"average": 4.5, "count": 100},
    }

    response = client_mock_service.get("/catalog/releases/123/stats")

    assert response.status_code == 200
    assert response.json() == {"have": 10, "want": 20, "rating": {"average": 4.5, "count": 100}}


# /releases/{id}/stats sem community
def test_release_stats_not_found(client_mock_service, mock_service):
    mock_service.get_release_stats.return_value = None

    response = client_mock_service.get("/catalog/releases/123/stats")

    assert response.status_code == 404


# erro propagado
def test_release_stats_propagates_exception(client_mock_service, mock_service):
    mock_service.get_release_stats.side_effect = DiscogsNotFound()

    response = client_mock_service.get("/catalog/releases/123/stats")

    assert response.status_code == 404
