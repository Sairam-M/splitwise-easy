"""Step 15: who pays whom, so everyone is square."""

import importlib
import os
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
YOUR_TESTS = [ROOT / "tests" / "test_members.py", ROOT / "tests" / "test_expenses.py"]
SHEET_DB = ROOT / "sheet-for-tests.db"
GOA = {"Arjun": 1300, "Priya": 20600, "Kabir": -5600, "Meera": -7500, "Rohan": -8800}
GOA_PAYMENTS = [
    {"from": "Rohan", "to": "Priya", "amount": 8800},
    {"from": "Meera", "to": "Priya", "amount": 7500},
    {"from": "Kabir", "to": "Priya", "amount": 4300},
    {"from": "Kabir", "to": "Arjun", "amount": 1300},
]


def start_app(db_file):
    """Starts the app on the given database file."""
    os.environ["TRIP_DB"] = str(db_file)
    import app.db
    import app.main

    importlib.reload(app.db)
    importlib.reload(app.main)
    return TestClient(app.main.app)


def with_the_sheet():
    """The app on a fresh database holding only Arjun's sheet, loaded by scripts/load_trip.py."""
    SHEET_DB.unlink(missing_ok=True)
    client = start_app(SHEET_DB)
    from scripts import load_trip

    group_id, count = load_trip.load()
    assert count == 11, (
        f"The loader put in {count} bills, not 11: the dinner was loaded twice. Check DUPLICATE_ID in trip_facts.py (step 1)."
    )
    return client, group_id


def back_to_test_db():
    start_app(ROOT / "test.db")
    SHEET_DB.unlink(missing_ok=True)


def run_your_tests(bug=""):
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", *map(str, YOUR_TESTS)],
        cwd=ROOT, env={**os.environ, "TRIP_DB": str(ROOT / "test.db"), "BUG": bug}, capture_output=True, text=True,
    )
    return result.returncode, result.stdout





def test_who_pays_whom():
    try:
        client, group_id = with_the_sheet()
        assert client.get(f"/groups/{group_id}/balances").json() == GOA, "The balances for Arjun's sheet are wrong, so fix balances() first."
        response = client.get(f"/groups/{group_id}/settle-up")
        assert response.status_code == 200, (
            f"GET /groups/{group_id}/settle-up answered {response.status_code}. Add the settle-up endpoint to app/main.py."
        )
        assert response.json() == GOA_PAYMENTS, (
            f"For Arjun's sheet, settle-up gave {response.json()}. Expected {GOA_PAYMENTS}. "
            "Each payment is the smaller of what the debtor owes and what the creditor is owed."
        )
    finally:
        back_to_test_db()


def test_the_plan_has_settle_up():
    plan = (ROOT / "PLAN.md").read_text()
    assert "/settle-up" in plan, "Add Rohan's \"Who pays whom\" row, with its method and path, to the table in PLAN.md."


def test_your_tests_pass():
    code, output = run_your_tests()
    assert code == 0, "Your tests fail on your app. Run python -m pytest tests/test_members.py tests/test_expenses.py:\n" + output[-1500:]



def test_settle_up_of_a_missing_group_is_404():
    client = start_app(ROOT / "test.db")
    response = client.get("/groups/999999/settle-up")
    assert response.status_code == 404, (
        f"Settle-up for a group that doesn't exist answered {response.status_code}. Use group_balances(group_id), which already says 404."
    )
