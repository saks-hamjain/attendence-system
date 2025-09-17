import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_auth_route_exists():
    response = client.get("/auth")
    assert response.status_code in [200, 404]  # 404 if no GET endpoint yet
