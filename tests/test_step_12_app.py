"""Step 12: the trip lives in a SQLite database, so it survives a restart."""

import importlib
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
YOUR_TESTS = [ROOT / "tests" / "test_members.py", ROOT / "tests" / "test_expenses.py"]
FIVE = ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]


def restart():
    """Loads app/main.py again from scratch, like the server does after a restart."""
    import app.main

    importlib.reload(app.main)
    return TestClient(app.main.app)


def run_your_tests(bug=None):
    env = {**os.environ, "BUG": bug} if bug else dict(os.environ)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "tests.bugs_for_step_12", *map(str, YOUR_TESTS)],
        cwd=ROOT, env=env, capture_output=True, text=True,
    )
    return result.returncode, result.stdout


def goa_with_dinner(client, amount=60000):
    group_id = client.post("/groups", json={"name": "Goa trip"}).json()["id"]
    for name in FIVE:
        client.post(f"/groups/{group_id}/members", json={"name": name})
    dinner = {"description": "Dinner", "amount": amount, "paid_by": "Kabir", "shared_by": FIVE}
    expense_id = client.post(f"/groups/{group_id}/expenses", json=dinner).json()["id"]
    return group_id, expense_id


def test_the_group_is_in_the_database():
    client = restart()
    group_id = client.post("/groups", json={"name": "Goa trip"}).json()["id"]
    client.post(f"/groups/{group_id}/members", json={"name": "Arjun"})
    db = sqlite3.connect(os.environ["TRIP_DB"])
    row = db.execute("SELECT name FROM groups WHERE id = ?", (group_id,)).fetchone()
    members = db.execute("SELECT name FROM members WHERE group_id = ?", (group_id,)).fetchall()
    db.close()
    assert row == ("Goa trip",), f"Group {group_id} isn't in the groups table. Does create_group() call db.add_group()?"
    assert members == [("Arjun",)], f"The members table has {members} for the group. Does add_member() call db.add_member()?"


def test_the_trip_survives_a_restart():
    group_id, expense_id = goa_with_dinner(restart())
    client = restart()
    response = client.get(f"/groups/{group_id}")
    assert response.status_code == 200, f"After a restart, GET /groups/{group_id} answered {response.status_code}. Read the group from the database."
    assert response.json()["members"] == FIVE, f"After a restart, the group's members are {response.json()['members']}."
    bills = client.get(f"/groups/{group_id}/expenses").json()
    assert [b["id"] for b in bills] == [expense_id], f"After a restart, the group's bills are {bills}."
    assert bills[0]["shared_by"] == FIVE and bills[0]["amount"] == 60000, f"The dinner came back as {bills[0]}."


def test_a_fix_survives_a_restart():
    group_id, expense_id = goa_with_dinner(restart())
    restart().patch(f"/groups/{group_id}/expenses/{expense_id}", json={"amount": 6000})
    bills = restart().get(f"/groups/{group_id}/expenses").json()
    assert [b["amount"] for b in bills] == [6000], (
        f"After a PATCH to ₹6,000 and a restart, the dinner is {bills}. PATCH must save the change with db.save_expense()."
    )


def test_your_tests_pass():
    for path in YOUR_TESTS:
        assert path.exists(), f"There's no tests/{path.name}."
    code, output = run_your_tests()
    assert code == 0, "Your tests fail on your app. Run python -m pytest tests/test_members.py tests/test_expenses.py:\n" + output[-1500:]
