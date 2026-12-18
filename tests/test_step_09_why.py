"""Step 9 why: pydantic checks the shape before your code runs, your code checks what only your data knows,
and PATCH changes part of a record while PUT replaces all of it."""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from tests.test_step_09_app import YOUR_TESTS, bill, make_goa_trip, run_your_tests

client = TestClient(app)


def test_a_negative_amount_never_reaches_your_code():
    group_id = make_goa_trip()
    response = client.post(f"/groups/{group_id}/expenses", json=bill("Dinner", -6000, "Kabir"))
    assert response.status_code == 422, f"A bill of -₹6,000 answered {response.status_code}. Which rule stops it?"
    assert "amount" in str(response.json()["detail"]), (
        "The 422 for a negative amount should come from pydantic, and name the amount field: Field(gt=0)."
    )


def test_a_stranger_cant_pay():
    group_id = make_goa_trip()
    response = client.post(f"/groups/{group_id}/expenses", json=bill("Dinner", 6000, "Rahul"))
    assert response.status_code == 422, (
        f"Rahul paid for a bill in Goa, and the app answered {response.status_code}. "
        "Pydantic can't know who's in the group: only your code can check."
    )
    response = client.post(f"/groups/{group_id}/expenses", json=bill("Dinner", 6000, "Kabir", ["Kabir", "Rahul"]))
    assert response.status_code == 422, "Rahul can't share a bill either: check shared_by too."


def test_put_needs_the_whole_expense():
    group_id = make_goa_trip()
    expense_id = client.post(f"/groups/{group_id}/expenses", json=bill("Dinner", 60000, "Kabir")).json()["id"]
    response = client.put(f"/groups/{group_id}/expenses/{expense_id}", json={"amount": 6000})
    assert response.status_code == 422, (
        f"PUT with only an amount answered {response.status_code}. PUT replaces the whole expense, "
        "so it needs all four fields: it should take a NewExpense."
    )


def test_patch_keeps_the_rest():
    group_id = make_goa_trip()
    expense_id = client.post(f"/groups/{group_id}/expenses", json=bill("Dinner", 60000, "Kabir")).json()["id"]
    response = client.patch(f"/groups/{group_id}/expenses/{expense_id}", json={"amount": 6000})
    assert response.status_code == 200, f"PATCH with only an amount answered {response.status_code} {response.text}."
    fixed = response.json()
    assert fixed["amount"] == 6000, f"After the PATCH, the amount is {fixed['amount']}, not 6000."
    assert fixed["description"] == "Dinner" and fixed["paid_by"] == "Kabir", (
        f"PATCH changed more than the amount: {fixed}. Use exclude_unset=True, so fields you didn't send stay as they were."
    )


def test_a_missing_expense_is_404():
    group_id = make_goa_trip()
    client.post(f"/groups/{group_id}/expenses", json=bill("Dinner", 60000, "Kabir"))
    assert client.patch(f"/groups/{group_id}/expenses/1", json={"amount": 6000}).status_code == 200, (
        "Make fixing an expense with PATCH work first."
    )
    response = client.patch(f"/groups/{group_id}/expenses/99999", json={"amount": 6000})
    assert response.status_code == 404, f"Fixing expense 99999 answered {response.status_code}. It doesn't exist."


@pytest.mark.parametrize("bug, what", [
    ("negative_amount", "a -₹6,000 bill is accepted"),
    ("stranger", "Rahul, who isn't in the group, can pay for a bill"),
])
def test_your_tests_catch_bug_4(bug, what):
    assert YOUR_TESTS.exists(), "There's no tests/test_expenses.py yet."
    code, _ = run_your_tests(bug)
    assert code != 0, f"Bug #4 is back ({what}), but all your tests still pass. Write a test that catches it."
