"""Step 3: the API answers /health and /split."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_says_ok():
    body = client.get("/health").json()
    assert body.get("status") == "ok" and body.get("app") == "splitwise", (
        f'/health should include "status": "ok" and "app": "splitwise". It returned {body}.'
    )
    assert isinstance(body.get("splits_done"), int), (
        f'/health should include "splits_done" as a whole number. It returned {body}.'
    )


def test_split_the_villa():
    response = client.get("/split", params={"amount": 30000, "people": 5})
    assert response.status_code == 200, (
        "GET /split?amount=30000&people=5 should work. Did you add the endpoint?"
    )
    assert response.json() == {"share": 6000}, (
        f"₹30,000 between 5 people is ₹6,000 each. /split returned {response.json()}."
    )
