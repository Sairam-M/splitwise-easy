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


def test_amounts_can_have_paise():
    response = client.get("/split", params={"amount": 1000.5, "people": 2})
    assert response.status_code == 200, (
        "amount=1000.5 should work: amounts can have paise. "
        "The script reads amount with float(). What type hint matches that?"
    )
    assert response.json() == {"share": 500.25}
