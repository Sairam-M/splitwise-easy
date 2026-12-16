"""Step 6 why: the status code fits what happened. 201 for created, 404 for not there."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, raise_server_exceptions=False)



def test_creating_answers_201():
    response = client.post("/groups", json={"name": "Goa trip"})
    assert response.status_code == 201, (
        f"Creating a group answered {response.status_code}. "
        "Something new exists now: which code says that?"
    )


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
