"""Step 4: GET /split works for a real expense."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_split_the_villa():
    response = client.get("/split", params={"amount": 30000, "people": 5})
    assert response.status_code == 200, (
        "GET /split?amount=30000&people=5 should work. Did you add the endpoint?"
    )
    assert response.json() == {"share": 6000}, (
        f"₹30,000 between 5 people is ₹6,000 each. /split returned {response.json()}."
    )
