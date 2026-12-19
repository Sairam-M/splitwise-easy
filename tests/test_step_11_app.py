"""Step 11: split a bill into whole paise that add up, and show each person's share."""

import os
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app

ROOT = Path(__file__).resolve().parent.parent
YOUR_TESTS = ROOT / "tests" / "test_splitting.py"
PLAN = ROOT / "PLAN.md"
FIVE = ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]
SCOOTERS = ["Arjun", "Kabir", "Rohan"]

client = TestClient(app)


def split_paise():
    import app.splitting as splitting

    assert hasattr(splitting, "split_paise"), "Add split_paise(total_paise, people) to app/splitting.py."
    return splitting.split_paise


def run_your_tests(bug=None):
    env = {**os.environ, "BUG": bug} if bug else dict(os.environ)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "tests.bugs_for_step_11", str(YOUR_TESTS)],
        cwd=ROOT, env=env, capture_output=True, text=True,
    )
    return result.returncode, result.stdout


def goa_with_bill(amount=1000, shared_by=SCOOTERS):
    group_id = client.post("/groups", json={"name": "Goa trip"}).json()["id"]
    for name in FIVE:
        client.post(f"/groups/{group_id}/members", json={"name": name})
    bill = {"description": "Scooter scratch", "amount": amount, "paid_by": "Kabir", "shared_by": shared_by}
    expense_id = client.post(f"/groups/{group_id}/expenses", json=bill).json()["id"]
    return group_id, expense_id


def shares_of(group_id, expense_id):
    response = client.get(f"/groups/{group_id}/expenses/{expense_id}/shares")
    assert response.status_code == 200, (
        f"GET /groups/{group_id}/expenses/{expense_id}/shares answered {response.status_code} {response.text}. "
        "Did you add the endpoint?"
    )
    return response.json()


def test_the_scratch_splits_to_the_paisa():
    shares = split_paise()(100000, 3)
    assert shares == [33334, 33333, 33333], (
        f"split_paise(100000, 3) gave {shares}. Expected [33334, 33333, 33333]: "
        "33333 each, and the 1 spare paisa goes to the first person."
    )


def test_spare_paise_go_to_the_first_ones():
    shares = split_paise()(10000, 7)
    assert shares == [1429, 1429, 1429, 1429, 1428, 1428, 1428], (
        f"split_paise(10000, 7) gave {shares}. 10000 // 7 is 1428, with 4 paise spare: "
        "the first four get one more each."
    )


def test_each_person_sees_their_share():
    group_id, expense_id = goa_with_bill()
    shares = shares_of(group_id, expense_id)
    assert shares == {"Arjun": 333.34, "Kabir": 333.33, "Rohan": 333.33}, (
        f"The ₹1,000 scratch between Arjun, Kabir and Rohan gave {shares}. Expected Arjun 333.34, "
        "Kabir 333.33 and Rohan 333.33, in rupees."
    )


def test_the_plan_has_the_new_row():
    text = PLAN.read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if "/shares" in line]
    assert rows, "Add Kabir's wish to the What we need table in PLAN.md, with its method and path."
    assert any("GET" in line and "{expense_id}" in line for line in rows), (
        f"Your row needs GET and the path /groups/{{group_id}}/expenses/{{expense_id}}/shares. It says: {rows[0].strip()}"
    )


def test_your_tests_pass():
    assert YOUR_TESTS.exists(), "There's no tests/test_splitting.py yet."
    code, output = run_your_tests()
    assert code == 0, "Your tests fail on your app. Run python -m pytest tests/test_splitting.py:\n" + output[-1500:]
