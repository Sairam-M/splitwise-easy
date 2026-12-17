"""Step 7: add members to a group, and show the group."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
FRIENDS = ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]


def test_add_the_five_friends_and_see_them():
    group = client.post("/groups", json={"name": "Goa trip"}).json()
    assert group.get("members") == [], "A new group should start with an empty members list."
    for name in FRIENDS:
        response = client.post(f"/groups/{group['id']}/members", json={"name": name})
        assert response.status_code == 201, (
            f"Adding {name} answered {response.status_code}. Is add_member() still a stub?"
        )
    response = client.get(f"/groups/{group['id']}")
    assert response.status_code == 200, (
        f"GET /groups/{group['id']} answered {response.status_code}. Is get_group() still a stub?"
    )
    assert response.json() == {"id": group["id"], "name": "Goa trip", "members": FRIENDS}


def test_each_group_has_its_own_url():
    goa = client.post("/groups", json={"name": "Goa trip"}).json()
    flat = client.post("/groups", json={"name": "Flat 4B"}).json()
    assert client.get(f"/groups/{goa['id']}").json()["name"] == "Goa trip"
    assert client.get(f"/groups/{flat['id']}").json()["name"] == "Flat 4B"
