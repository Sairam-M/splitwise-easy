"""Step 10 why: PUT replaces a whole record and PATCH changes only what you send, and a check guards every door."""

from fastapi.testclient import TestClient

from app.main import app
from tests.test_step_10_app import YOUR_TESTS, goa_with_dinner, run_your_tests

client = TestClient(app)


def test_put_needs_the_whole_bill():
    group_id, expense_id = goa_with_dinner()
    response = client.put(f"/groups/{group_id}/expenses/{expense_id}", json={"amount": 6000})
    assert response.status_code == 422, (
        f"PUT with only an amount answered {response.status_code}. PUT replaces the whole bill, "
        "so it should take a NewExpense, with all four fields."
    )


def test_patch_keeps_the_rest():
    group_id, expense_id = goa_with_dinner()
    fixed = client.patch(f"/groups/{group_id}/expenses/{expense_id}", json={"amount": 6000}).json()
    assert fixed.get("description") == "Dinner" and fixed.get("paid_by") == "Kabir", (
        f"PATCH changed more than the amount: {fixed}. Use exclude_unset=True, so fields you didn't send stay as they were."
    )


def test_patch_still_checks_the_amount():
    group_id, expense_id = goa_with_dinner()
    response = client.patch(f"/groups/{group_id}/expenses/{expense_id}", json={"amount": -6000})
    assert response.status_code == 422, "PATCH let a -₹6,000 bill through. Keep gt=0 on ExpenseChanges.amount."


def test_every_door_checks_members():
    group_id, expense_id = goa_with_dinner()
    patch = client.patch(f"/groups/{group_id}/expenses/{expense_id}", json={"paid_by": "Rahul"})
    assert patch.status_code == 422, f"PATCH made Rahul pay, and answered {patch.status_code}."
    whole = {"description": "Dinner", "amount": 6000, "paid_by": "Rahul", "shared_by": ["Rahul"]}
    put = client.put(f"/groups/{group_id}/expenses/{expense_id}", json=whole)
    assert put.status_code == 422, f"PUT made Rahul pay, and answered {put.status_code}."


def test_a_missing_bill_is_404():
    group_id, expense_id = goa_with_dinner()
    assert client.patch(f"/groups/{group_id}/expenses/{expense_id}", json={"amount": 6000}).status_code == 200, (
        "Make PATCH work first."
    )
    response = client.patch(f"/groups/{group_id}/expenses/99999", json={"amount": 6000})
    assert response.status_code == 404, f"Fixing bill 99999 answered {response.status_code}. It doesn't exist."


def test_your_tests_catch_bug_6():
    assert YOUR_TESTS.exists(), "There's no tests/test_expenses.py yet."
    code, _ = run_your_tests("patch_stranger")
    assert code != 0, "Bug #6 is back (PATCH lets Rahul pay), but all your tests still pass. Add a test that catches it."
