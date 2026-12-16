"""Step 6: read a group back by its id."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_read_back_the_goa_trip():
    group = client.post("/groups", json={"name": "Goa trip"}).json()
    response = client.get(f"/groups/{group['id']}")
    assert response.status_code == 200, (
        f"GET /groups/{group['id']} should show the group you just made. "
        f"It answered {response.status_code}. Does group_id have a type hint?"
    )
    assert response.json() == group


def test_each_group_has_its_own_url():
    goa = client.post("/groups", json={"name": "Goa trip"}).json()
    flat = client.post("/groups", json={"name": "Flat 4B"}).json()
    assert client.get(f"/groups/{goa['id']}").json()["name"] == "Goa trip"
    assert client.get(f"/groups/{flat['id']}").json()["name"] == "Flat 4B"
