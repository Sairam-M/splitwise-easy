"""Step 14 why: balances are worked out fresh, the payments really square everyone, and you can explain it."""

import importlib
import os
import re
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
FOUR = ["Arjun", "Priya", "Kabir", "Meera"]


def start_app():
    os.environ["TRIP_DB"] = str(ROOT / "test.db")
    import app.db
    import app.main

    importlib.reload(app.db)
    importlib.reload(app.main)
    return TestClient(app.main.app)


def make_group(client, names):
    group_id = client.post("/groups", json={"name": "Check"}).json()["id"]
    for name in names:
        client.post(f"/groups/{group_id}/members", json={"name": name})
    return group_id


def ask(client, path):
    response = client.get(path)
    assert response.status_code == 200, f"GET {path} answered {response.status_code}. Add that endpoint to app/main.py first."
    return response.json()


def bill(amount, paid_by, shared_by):
    return {"description": "Bill", "amount": amount, "paid_by": paid_by, "shared_by": shared_by}


def test_a_fixed_bill_fixes_the_balances():
    client = start_app()
    group_id = make_group(client, FOUR)
    dinner = client.post(f"/groups/{group_id}/expenses", json=bill(12000, "Kabir", FOUR)).json()
    client.patch(f"/groups/{group_id}/expenses/{dinner['id']}", json={"amount": 6000})
    got = ask(client, f"/groups/{group_id}/balances")
    assert got["Kabir"] == 4500, (
        f"After fixing the dinner to ₹6,000, Kabir's balance is {got['Kabir']}, not 4500. Work balances out from the bills every time."
    )


def test_the_payments_square_everyone():
    client = start_app()
    group_id = make_group(client, FOUR)
    client.post(f"/groups/{group_id}/expenses", json=bill(1000, "Arjun", ["Arjun", "Priya", "Kabir"]))
    client.post(f"/groups/{group_id}/expenses", json=bill(2500, "Priya", FOUR))
    client.post(f"/groups/{group_id}/expenses", json=bill(700, "Meera", ["Meera", "Kabir"]))
    left = ask(client, f"/groups/{group_id}/balances")
    payments = ask(client, f"/groups/{group_id}/settle-up")
    for p in payments:
        assert p["from"] != p["to"] and p["amount"] > 0, f"{p} isn't a real payment."
        left[p["from"]] += p["amount"]
        left[p["to"]] -= p["amount"]
    assert all(abs(amount) <= 0.02 for amount in left.values()), (
        f"After the payments {payments}, people are still at {left}. Keep paying until nobody owes more than a paisa."
    )


def test_square_already_means_no_payments():
    client = start_app()
    group_id = make_group(client, ["Arjun", "Priya"])
    client.post(f"/groups/{group_id}/expenses", json=bill(500, "Arjun", ["Arjun"]))
    payments = ask(client, f"/groups/{group_id}/settle-up")
    assert payments == [], f"Nobody owes anything, but settle-up gave {payments}. Stop when the amount is under a paisa."


def test_you_explained_it_back():
    text = (ROOT / "EXPLAIN.md").read_text()
    answers = re.split(r"^## .*$", text, flags=re.MULTILINE)[1:]
    assert len(answers) == 5, "EXPLAIN.md should still have its five ## questions."
    for number, answer in enumerate(answers, start=1):
        assert "Your answer here." not in answer, f"Question {number} in EXPLAIN.md still says \"Your answer here.\""
        assert len(answer.split()) >= 20, f"Question {number} in EXPLAIN.md has a very short answer. Say it in a few sentences, as you would to your friend."
