"""Step 14: balances that add up to zero, and Arjun's ₹1,300 back."""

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
        [sys.executable, "-m", "pytest", "-q", "-p", "tests.bugs_for_step_14", *map(str, YOUR_TESTS)],
        cwd=ROOT, env={**os.environ, "TRIP_DB": str(ROOT / "test.db"), "BUG": bug}, capture_output=True, text=True,
    )
    return result.returncode, result.stdout


def test_the_goa_balances():
    try:
        client, group_id = with_the_sheet()
        response = client.get(f"/groups/{group_id}/balances")
        assert response.status_code == 200, (
            f"GET /groups/{group_id}/balances answered {response.status_code}. Add the balances endpoint to app/main.py."
        )
        got = response.json()
        assert got == GOA, (
            f"Arjun's sheet gave the balances {got}, but by hand it's {GOA} (Arjun's ₹1,300 from step 1). "
            "In balances(), add each bill's amount to the payer, and take one share off everyone in shared_by, payer included."
        )
    finally:
        back_to_test_db()


def test_a_split_that_doesnt_divide_is_rounded():
    client = start_app(ROOT / "test.db")
    group_id = client.post("/groups", json={"name": "Station taxi"}).json()["id"]
    for name in ["Meera", "Kabir", "Rohan"]:
        client.post(f"/groups/{group_id}/members", json={"name": name})
    client.post(f"/groups/{group_id}/expenses", json={
        "description": "Taxi", "amount": 1000, "paid_by": "Meera", "shared_by": ["Meera", "Kabir", "Rohan"],
    })
    got = client.get(f"/groups/{group_id}/balances").json()
    assert got == {"Meera": 666.67, "Kabir": -333.33, "Rohan": -333.33}, (
        f"₹1,000 paid by Meera for three gave {got}. Round each balance to 2 places at the end: round(amount, 2)."
    )


def test_balances_of_a_missing_group_is_404():
    client = start_app(ROOT / "test.db")
    response = client.get("/groups/999999/balances")
    assert response.status_code == 404, (
        f"Balances for a group that doesn't exist answered {response.status_code}. Start with get_group(group_id), like the other endpoints."
    )




def test_your_tests_pass():
    assert "def test_balances_add_to_zero" in (ROOT / "tests" / "test_expenses.py").read_text(), (
        "There's no test_balances_add_to_zero() in tests/test_expenses.py."
    )
    code, output = run_your_tests()
    assert code == 0, "Your tests fail on your app. Run python -m pytest tests/test_members.py tests/test_expenses.py:\n" + output[-1500:]


def test_your_tests_catch_a_lost_share():
    code, output = run_your_tests("payer_share_forgotten")
    assert code != 0, (
        "Mona put back a bug: the payer's own share is never taken off, so balances add up to more than zero. "
        "Your tests all passed anyway. test_balances_add_to_zero() should check the balances, or their sum, for a bill the payer shares."
    )
