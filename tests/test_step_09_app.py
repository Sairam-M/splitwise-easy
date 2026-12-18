"""Step 9: record, list and filter expenses."""

import os
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app

ROOT = Path(__file__).resolve().parent.parent
YOUR_TESTS = ROOT / "tests" / "test_expenses.py"
FIVE = ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]

client = TestClient(app)


def run_your_tests(bug=None):
    env = {**os.environ, "BUG": bug} if bug else dict(os.environ)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "tests.bugs_for_step_09", str(YOUR_TESTS)],
        cwd=ROOT, env=env, capture_output=True, text=True,
    )
    return result.returncode, result.stdout


def make_goa_trip():
    group_id = client.post("/groups", json={"name": "Goa trip"}).json()["id"]
    for name in FIVE:
        client.post(f"/groups/{group_id}/members", json={"name": name})
    return group_id


def bill(description, amount, paid_by, shared_by=FIVE):
    return {"description": description, "amount": amount, "paid_by": paid_by, "shared_by": shared_by}


def test_record_and_list_expenses():
    group_id = make_goa_trip()
    villa = client.post(f"/groups/{group_id}/expenses", json=bill("Villa", 30000, "Priya"))
    assert villa.status_code == 201, f"Adding the villa answered {villa.status_code} {villa.text}."
    assert "id" in villa.json(), "A new expense should come back with its id, so it can be fixed later."
    client.post(f"/groups/{group_id}/expenses", json=bill("Dinner", 6000, "Kabir"))
    listed = client.get(f"/groups/{group_id}/expenses")
    assert listed.status_code == 200
    assert [e["description"] for e in listed.json()] == ["Villa", "Dinner"], (
        f"GET /groups/{group_id}/expenses returned {listed.json()}. It should list both, in order."
    )


def test_filter_by_who_paid():
    group_id = make_goa_trip()
    client.post(f"/groups/{group_id}/expenses", json=bill("Villa", 30000, "Priya"))
    client.post(f"/groups/{group_id}/expenses", json=bill("Dinner", 6000, "Kabir"))
    kabirs = client.get(f"/groups/{group_id}/expenses", params={"paid_by": "Kabir"}).json()
    assert [e["description"] for e in kabirs] == ["Dinner"], (
        f"?paid_by=Kabir returned {kabirs}. It should return only the bills Kabir paid."
    )


def test_a_missing_group_has_no_expenses():
    response = client.get("/groups/99999/expenses")
    assert response.status_code == 404, f"Listing expenses of group 99999 answered {response.status_code}."


def test_your_tests_pass():
    assert YOUR_TESTS.exists(), "There's no tests/test_expenses.py yet. Bug #4's tests go in that file."
    code, output = run_your_tests()
    assert code == 0, "Your tests fail on your app. Run python -m pytest tests/test_expenses.py:\n" + output[-1500:]
