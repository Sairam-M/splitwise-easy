"""Step 7 why: a group that doesn't exist is a 404, not a crash or an empty 200."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, raise_server_exceptions=False)


def test_missing_group_is_404():
    group = client.post("/groups", json={"name": "Goa trip"}).json()
    assert client.get(f"/groups/{group['id']}").status_code == 200, (
        "Make GET /groups/{group_id} work for a real group first."
    )
    response = client.get("/groups/99999")
    assert response.status_code != 500, (
        "GET /groups/99999 crashed with a 500. A group that doesn't exist isn't a server error."
    )
    assert response.status_code == 404, (
        f"GET /groups/99999 answered {response.status_code} {response.text}. "
        "There's no such group: which code says that?"
    )


def test_adding_to_a_missing_group_is_404():
    group = client.post("/groups", json={"name": "Goa trip"}).json()
    assert client.get(f"/groups/{group['id']}").status_code == 200, (
        "Make GET /groups/{group_id} work for a real group first."
    )
    response = client.post("/groups/99999/members", json={"name": "Kabir"})
    assert response.status_code == 404, (
        f"Adding a member to a group that doesn't exist answered {response.status_code}. "
        "Does add_member() have the same check as get_group()?"
    )
