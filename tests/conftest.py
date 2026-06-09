import pytest
from fastapi.testclient import TestClient
from src.api import app


@pytest.fixture
def client():
    # TODO: верните TestClient(app)
    return TestClient(app)
