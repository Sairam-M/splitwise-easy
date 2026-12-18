"""Step 10: fix a bill with PUT or PATCH."""

import os
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app

ROOT = Path(__file__).resolve().parent.parent
YOUR_TESTS = ROOT / "tests" / "test_expenses.py"
PLAN = ROOT / "PLAN.md"
FIVE = ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]

client = TestClient(app)


def run_your_tests(bug=None):
    env = {**os.environ, "BUG": bug} if bug else dict(os.environ)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "tests.bugs_for_step_10", str(YOUR_TESTS)],
        cwd=ROOT, env=env, capture_output=True, text=True,
    )
    return result.returncode, result.stdout


def goa_with_dinner(amount=60000):
    group_id = client.post("/groups", json={"name": "Goa trip"}).json()["id"]
    for name in FIVE:
        client.post(f"/groups/{group_id}/members", json={"name": name})
    dinner = {"description": "Dinner", "amount": amount, "paid_by": "Kabir", "shared_by": FIVE}
    expense_id = client.post(f"/groups/{group_id}/expenses", json=dinner).json()["id"]
    return group_id, expense_id


def test_put_replaces_the_whole_bill():
    group_id, expense_id = goa_with_dinner()
    whole = {"description": "Dinner at the beach shack", "amount": 6000, "paid_by": "Kabir", "shared_by": FIVE}
    response = client.put(f"/groups/{group_id}/expenses/{expense_id}", json=whole)
    assert response.status_code == 200, f"PUT with a whole bill answered {response.status_code} {response.text}."
    fixed = response.json()
    assert fixed["amount"] == 6000 and fixed["description"] == "Dinner at the beach shack"
    assert fixed["id"] == expense_id, "PUT should keep the bill's id."


def test_patch_fixes_just_the_amount():
    group_id, expense_id = goa_with_dinner()
    response = client.patch(f"/groups/{group_id}/expenses/{expense_id}", json={"amount": 6000})
    assert response.status_code == 200, f"PATCH with only an amount answered {response.status_code} {response.text}."
    listed = client.get(f"/groups/{group_id}/expenses").json()
    assert [e["amount"] for e in listed] == [6000], f"After the PATCH, the group's bills are {listed}."


def test_the_plan_has_the_new_rows():
    text = PLAN.read_text(encoding="utf-8")
    for method in ["PUT", "PATCH"]:
        rows = [line for line in text.splitlines() if method in line and "{expense_id}" in line]
        assert rows, f"Add a {method} row for /groups/{{group_id}}/expenses/{{expense_id}} to the contract in PLAN.md."


def test_your_tests_pass():
    code, output = run_your_tests()
    assert code == 0, "Your tests fail on your app. Run python -m pytest tests/test_expenses.py:\n" + output[-1500:]
