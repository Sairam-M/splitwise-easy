"""Step 5 why: creating something answers 201, not just 200."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_creating_answers_201():
    response = client.post("/groups", json={"name": "Goa trip"})
    assert response.status_code == 201, (
        f"Creating a group answered {response.status_code}. "
        "Something new exists now: which code says that?"
    )
