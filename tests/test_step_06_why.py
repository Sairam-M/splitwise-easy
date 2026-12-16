"""Step 6 why: a path identifies a record, a stub must not pretend to work, and pydantic checks a whole expense."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, raise_server_exceptions=False)


def parameters(method, path):
    return {p["name"]: p for p in app.openapi()["paths"][path][method].get("parameters", [])}


def test_a_group_is_identified_by_its_path():
    params = parameters("get", "/groups/{group_id}")
    assert params.get("group_id", {}).get("in") == "path", (
        "Show a group should take group_id from the path: /groups/{group_id}. "
        "The name in {} and the function parameter must match."
    )
    assert params["group_id"]["schema"].get("type") == "integer", (
        "group_id should have the int type hint. Ids are whole numbers."
    )


def test_a_stub_does_not_pretend_to_work():
    group_id = client.post("/groups", json={"name": "Goa trip"}).json()["id"]
    response = client.get(f"/groups/{group_id}/balances")
    pretends = response.status_code == 200 and response.json() in (None, {}, [])
    assert not pretends, (
        f"GET /groups/{group_id}/balances answered 200 with {response.text}. "
        "That says it worked when nothing was worked out. A stub should answer 501: not built yet."
    )


def test_an_expense_has_the_agreed_shape():
    schema = app.openapi()["components"]["schemas"].get("NewExpense")
    assert schema, "There's no NewExpense shape in /docs. Does add_expense() take one?"
    fields = schema["properties"]
    for name in ["description", "amount", "paid_by", "shared_by"]:
        assert name in fields, f"NewExpense is missing {name}."
    assert fields["shared_by"].get("type") == "array", "shared_by should be a list of names: list[str]."
