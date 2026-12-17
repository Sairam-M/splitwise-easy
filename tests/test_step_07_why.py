"""Step 7 why: a duplicate is a 409 conflict, and a missing group is a 404, not a crash or an empty 200."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, raise_server_exceptions=False)


def make_goa_trip():
    group = client.post("/groups", json={"name": "Goa trip"}).json()
    assert client.post(f"/groups/{group['id']}/members", json={"name": "Arjun"}).status_code == 201, (
        "Make adding a member work first."
    )
    return group["id"]


def test_same_name_twice_is_a_conflict():
    group_id = make_goa_trip()
    response = client.post(f"/groups/{group_id}/members", json={"name": "Arjun"})
    assert response.status_code == 409, (
        f"Adding Arjun twice answered {response.status_code}. "
        "The body is valid, but it clashes with who's already there: which code says that?"
    )
    assert client.get(f"/groups/{group_id}").json()["members"] == ["Arjun"], "Arjun should be in the group once."


def test_missing_group_is_404():
    make_goa_trip()
    response = client.get("/groups/99999")
    assert response.status_code != 500, (
        "GET /groups/99999 crashed with a 500. A group that doesn't exist isn't a server error."
    )
    assert response.status_code == 404, (
        f"GET /groups/99999 answered {response.status_code} {response.text}. "
        "There's no such group: which code says that?"
    )


def test_adding_to_a_missing_group_is_404():
    make_goa_trip()
    response = client.post("/groups/99999/members", json={"name": "Kabir"})
    assert response.status_code == 404, (
        f"Adding a member to a group that doesn't exist answered {response.status_code}. "
        "Does add_member() have the same check as get_group()?"
    )
