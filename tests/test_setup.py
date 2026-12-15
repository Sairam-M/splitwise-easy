"""Quick check that the project is set up: the API loads and answers."""

from fastapi.testclient import TestClient

from app.main import app


def test_api_starts_and_serves_docs():
    response = TestClient(app).get("/docs")
    assert response.status_code == 200
