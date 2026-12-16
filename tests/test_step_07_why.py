"""Step 7 why: a duplicate is a 409 conflict."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, raise_server_exceptions=False)
FRIENDS = ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]


def make_goa_trip():
    group = client.post("/groups", json={"name": "Goa trip"}).json()
    for name in FRIENDS:
        client.post(f"/groups/{group['id']}/members", json={"name": name})
    return group["id"]


def test_same_name_twice_is_a_conflict():
    group_id = make_goa_trip()
    response = client.post(f"/groups/{group_id}/members", json={"name": "Arjun"})
    assert response.status_code == 409, (
        f"Adding Arjun twice answered {response.status_code}. "
        "The body is valid, but it clashes with who's already there: which code says that?"
    )


def test_same_person_written_differently_is_a_conflict():
    group_id = make_goa_trip()
    for name in ["arjun", " Arjun", "ARJUN "]:
        response = client.post(f"/groups/{group_id}/members", json={"name": name})
        assert response.status_code == 409, (
            f"{name!r} is still Arjun, but it answered {response.status_code}. "
            "Clean up both names with .strip().lower() before comparing."
        )
    assert len(client.get(f"/groups/{group_id}").json()["members"]) == 5


def test_members_of_a_missing_group_is_404():
    group = client.post("/groups", json={"name": "Goa trip"}).json()
    assert client.post(f"/groups/{group['id']}/members", json={"name": "Arjun"}).status_code == 201, (
        "Make adding a member to a real group work first."
    )
    response = client.post("/groups/99999/members", json={"name": "Arjun"})
    assert response.status_code == 404, (
        f"Adding a member to a group that doesn't exist answered {response.status_code}, not 404."
    )

