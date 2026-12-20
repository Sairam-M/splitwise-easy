"""Step 13: bills get a category, and an old database is upgraded by a migration, keeping every row."""

import importlib
import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
YOUR_TESTS = [ROOT / "tests" / "test_members.py", ROOT / "tests" / "test_expenses.py"]
FIVE = ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]
OLD_DB = ROOT / "old-trip-for-tests.db"


def start_app(db_file):
    """Starts the app on the given database file, like a restart on someone else's laptop."""
    os.environ["TRIP_DB"] = str(db_file)
    import app.db
    import app.main

    importlib.reload(app.db)
    importlib.reload(app.main)
    return TestClient(app.main.app)


def make_old_database():
    """A trip.db as step 12 left it: no category column, one group, five friends, the villa."""
    OLD_DB.unlink(missing_ok=True)
    db = sqlite3.connect(OLD_DB)
    db.executescript("""
        CREATE TABLE groups (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
        CREATE TABLE members (group_id INTEGER NOT NULL REFERENCES groups(id), name TEXT NOT NULL);
        CREATE TABLE expenses (id INTEGER PRIMARY KEY, group_id INTEGER NOT NULL REFERENCES groups(id),
            description TEXT NOT NULL, amount REAL NOT NULL, paid_by TEXT NOT NULL, shared_by TEXT NOT NULL);
        INSERT INTO groups (name) VALUES ('Goa trip');
    """)
    db.executemany("INSERT INTO members (group_id, name) VALUES (1, ?)", [(n,) for n in FIVE])
    db.execute(
        "INSERT INTO expenses (group_id, description, amount, paid_by, shared_by) VALUES (1, 'Villa', 30000, 'Priya', ?)",
        (json.dumps(FIVE),),
    )
    db.commit()
    db.close()


def back_to_test_db():
    start_app(ROOT / "test.db")


def run_your_tests(bug=""):
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "tests.bugs_for_step_13", *map(str, YOUR_TESTS)],
        cwd=ROOT, env={**os.environ, "TRIP_DB": str(ROOT / "test.db"), "BUG": bug}, capture_output=True, text=True,
    )
    return result.returncode, result.stdout


def dinner(category=None):
    bill = {"description": "Dinner", "amount": 6000, "paid_by": "Kabir", "shared_by": FIVE}
    if category:
        bill["category"] = category
    return bill


def test_a_bill_has_a_category():
    client = start_app(ROOT / "test.db")
    group_id = client.post("/groups", json={"name": "Goa trip"}).json()["id"]
    for name in FIVE:
        client.post(f"/groups/{group_id}/members", json={"name": name})
    food = client.post(f"/groups/{group_id}/expenses", json=dinner("food"))
    assert food.status_code == 201, f"Adding a bill with a category answered {food.status_code} {food.text}."
    assert food.json().get("category") == "food", (
        f"A bill sent with \"category\": \"food\" came back as {food.json()}. Add category to the INSERT in db.add_expense()."
    )
    plain = client.post(f"/groups/{group_id}/expenses", json=dinner()).json()
    assert plain.get("category") == "other", f"A bill sent without a category came back as {plain}. Default it to \"other\"."
    fixed = client.patch(f"/groups/{group_id}/expenses/{plain['id']}", json={"category": "food"})
    assert fixed.json().get("category") == "food", (
        f"PATCH with a category answered {fixed.text}. Check category in ExpenseChanges."
    )
    listed = client.get(f"/groups/{group_id}/expenses").json()
    assert [b.get("category") for b in listed] == ["food", "food"], f"After the PATCH, the bills are {listed}. Add category = ? to the SET in db.save_expense()."


def test_an_old_database_is_upgraded():
    make_old_database()
    try:
        client = start_app(OLD_DB)
        bills = client.get("/groups/1/expenses")
        assert bills.status_code == 200, f"On a database from step 12, listing bills answered {bills.status_code} {bills.text}."
        assert [(b["description"], b.get("category")) for b in bills.json()] == [("Villa", "other")], (
            f"The old villa came back as {bills.json()}. The migration should add the column and mark old bills \"other\"."
        )
        new = client.post("/groups/1/expenses", json=dinner("food"))
        assert new.status_code == 201, f"Adding a bill to the upgraded database answered {new.status_code} {new.text}."
        db = sqlite3.connect(OLD_DB)
        version = db.execute("PRAGMA user_version").fetchone()[0]
        db.close()
        assert version == 1, f"The upgraded database says user_version {version}. migrate() should record migration 1."
    finally:
        back_to_test_db()
        OLD_DB.unlink(missing_ok=True)


def test_your_tests_pass():
    assert "def test_bill_has_a_category" in (ROOT / "tests" / "test_expenses.py").read_text(), (
        "There's no test_bill_has_a_category() in tests/test_expenses.py."
    )
    code, output = run_your_tests()
    assert code == 0, "Your tests fail on your app. Run python -m pytest tests/test_members.py tests/test_expenses.py:\n" + output[-1500:]


def test_your_tests_catch_a_lost_category():
    code, output = run_your_tests("category_forgotten")
    assert code != 0, (
        "Mona put back a bug: every new bill is saved as \"other\", whatever category you send. "
        "Your tests all passed anyway. test_bill_has_a_category() should add a \"food\" bill and assert it comes back as food."
    )
