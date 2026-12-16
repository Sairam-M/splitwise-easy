"""Step 5 why: data that creates something travels in the body, and creating answers 201."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_name_comes_from_the_body_not_the_url():
    response = client.post("/groups", json={"name": "Goa trip"})
    assert response.status_code in (200, 201), (
        "POST /groups with the body {\"name\": \"Goa trip\"} was refused. "
        "Does create_group() take group: NewGroup?"
    )
    response = client.post("/groups?name=Goa%20trip")
    assert response.status_code == 422, (
        "POST /groups?name=... with no body still made a group. "
        "The name should come from the request body now, not a query parameter."
    )


def test_creating_answers_201():
    response = client.post("/groups", json={"name": "Goa trip"})
    assert response.status_code == 201, (
        f"Creating a group answered {response.status_code}. "
        "Something new exists now: which code says that?"
    )
