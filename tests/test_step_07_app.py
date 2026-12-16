"""Step 7: show a group, with its members."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_read_back_the_goa_trip():
    group = client.post("/groups", json={"name": "Goa trip"}).json()
    for name in ["Meera", "Rohan"]:
        client.post(f"/groups/{group['id']}/members", json={"name": name})
    response = client.get(f"/groups/{group['id']}")
    assert response.status_code == 200, (
        f"GET /groups/{group['id']} should show the group. "
        f"It answered {response.status_code}. Does group_id have the int type hint?"
    )
    assert response.json() == {"id": group["id"], "name": "Goa trip", "members": ["Meera", "Rohan"]}


def test_each_group_has_its_own_url():
    goa = client.post("/groups", json={"name": "Goa trip"}).json()
    flat = client.post("/groups", json={"name": "Flat 4B"}).json()
    assert client.get(f"/groups/{goa['id']}").json()["name"] == "Goa trip"
    assert client.get(f"/groups/{flat['id']}").json()["name"] == "Flat 4B"
