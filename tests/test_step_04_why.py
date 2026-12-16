"""Step 4 why: FastAPI checks the inputs against your type hints before your code runs."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_missing_people_is_rejected():
    response = client.get("/split", params={"amount": 30000})
    assert response.status_code == 422, (
        "/split without people should be refused with 422. Is people a parameter of split()?"
    )


def test_words_are_rejected():
    response = client.get("/split", params={"amount": 30000, "people": "five"})
    assert response.status_code == 422, (
        "people=five should be refused with 422. Does people have a number type hint?"
    )


def test_half_a_person_is_rejected():
    response = client.get("/split", params={"amount": 30000, "people": 2.5})
    assert response.status_code == 422, (
        "people=2.5 should be refused with 422. The script reads people with int(), "
        "so what should its type hint be?"
    )
