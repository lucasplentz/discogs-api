from unittest.mock import AsyncMock

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.services.catalog_service import CatalogService, get_catalog_service


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.fixture
def client():
    app = create_app()
    return TestClient(app)


@pytest.fixture
def mock_client():
    return AsyncMock()


@pytest.fixture
def service(mock_client):
    return CatalogService(client=mock_client)


@pytest.fixture
def mock_service():
    return AsyncMock()


@pytest.fixture
def client_mock_service(mock_service):
    app = create_app()

    app.dependency_overrides[get_catalog_service] = lambda: mock_service

    return TestClient(app)
