"""Step 6: every row of the contract is in the app, as a stub or for real."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

CONTRACT = [
    ("post", "/groups", "Make a group"),
    ("post", "/groups/{group_id}/members", "Add a member"),
    ("get", "/groups/{group_id}", "Show a group"),
    ("post", "/groups/{group_id}/expenses", "Add an expense"),
    ("get", "/groups/{group_id}/expenses", "List expenses"),
    ("get", "/groups/{group_id}/balances", "Show balances"),
]


def test_every_row_of_the_contract_is_in_the_app():
    paths = app.openapi()["paths"]
    for method, path, what in CONTRACT:
        assert method in paths.get(path, {}), (
            f'"{what}" should be {method.upper()} {path}, but /docs has no such endpoint. '
            "Check the decorator's method and path against the contract."
        )


def test_making_a_group_still_works():
    response = client.post("/groups", json={"name": "Goa trip"})
    assert response.status_code == 201
