"""Step 9 why: pydantic checks the shape before your code runs, and your code checks what only your data knows."""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from tests.test_step_09_app import YOUR_TESTS, bill, make_goa_trip, run_your_tests

client = TestClient(app)


def test_a_negative_amount_never_reaches_your_code():
    group_id = make_goa_trip()
    response = client.post(f"/groups/{group_id}/expenses", json=bill("Dinner", -6000, "Kabir"))
    assert response.status_code == 422, f"A bill of -₹6,000 answered {response.status_code}. Which rule stops it?"
    detail = response.json()["detail"]
    from_pydantic = isinstance(detail, list) and any(
        d.get("loc") == ["body", "amount"] and d.get("type") == "greater_than" for d in detail
    )
    assert from_pydantic, (
        f"The 422 for a negative amount said {detail}. Let pydantic stop it before your code runs: "
        "amount: float = Field(gt=0)."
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


@pytest.mark.parametrize("bug, what", [
    ("negative_amount", "a -₹6,000 bill is accepted"),
    ("stranger", "Rahul, who isn't in the group, can pay for a bill"),
])
def test_your_tests_catch_bug_4(bug, what):
    assert YOUR_TESTS.exists(), "There's no tests/test_expenses.py yet."
    code, _ = run_your_tests(bug)
    assert code != 0, f"Bug #4 is back ({what}), but all your tests still pass. Write a test that catches it."
