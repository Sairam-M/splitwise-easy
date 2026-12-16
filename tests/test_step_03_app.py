"""Step 3: the server says it's alive."""

from fastapi.testclient import TestClient

from app.main import app


def test_health_says_ok():
    body = TestClient(app).get("/health").json()
    assert body == {"status": "ok", "app": "splitwise"}, (
        f'/health should return {{"status": "ok", "app": "splitwise"}}. It returned {body}.'
    )
