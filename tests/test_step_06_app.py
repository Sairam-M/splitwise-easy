"""Step 6: add members to a group."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
FRIENDS = ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]


def test_add_the_five_friends():
    group = client.post("/groups", json={"name": "Goa trip"}).json()
    for name in FRIENDS:
        response = client.post(f"/groups/{group['id']}/members", json={"name": name})
        assert response.status_code == 201, (
            f"Adding {name} answered {response.status_code}. "
            "Is there a POST /groups/{group_id}/members endpoint answering 201?"
        )
    assert response.json().get("members") == FRIENDS, (
        f"After adding the five friends, the group's members were {response.json().get('members')}."
    )


def test_new_groups_start_empty():
    group = client.post("/groups", json={"name": "Flat 4B"}).json()
    assert group.get("members") == [], "A new group should start with an empty members list."
