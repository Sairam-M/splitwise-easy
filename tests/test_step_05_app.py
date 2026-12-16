"""Step 5: create a group."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_the_goa_trip():
    response = client.post("/groups", json={"name": "Goa trip"})
    assert response.status_code != 422, (
        "POST /groups refused the body {\"name\": \"Goa trip\"}. "
        "Does create_group() take the body (group: NewGroup) instead of a name query parameter?"
    )
    assert response.status_code in (200, 201), (
        f"POST /groups should create a group. It answered {response.status_code}. "
        "Is the decorator @app.post(\"/groups\")?"
    )
    group = response.json()
    assert group.get("name") == "Goa trip", f"POST /groups returned {group}, without the name."
    assert "id" in group, f"POST /groups returned {group}, without an id."


def test_two_groups_get_different_ids():
    goa = client.post("/groups", json={"name": "Goa trip"}).json()
    flat = client.post("/groups", json={"name": "Flat 4B"}).json()
    assert goa["id"] != flat["id"], "Two groups got the same id."
