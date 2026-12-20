"""Step 14 why: balances are worked out fresh from the bills, every time."""

import importlib
import os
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



def test_only_bills_you_shared_count():
    client = start_app()
    group_id = make_group(client, FOUR)
    client.post(f"/groups/{group_id}/expenses", json=bill(3600, "Priya", ["Priya", "Kabir", "Meera"]))
    got = ask(client, f"/groups/{group_id}/balances")
    assert got == {"Arjun": 0, "Priya": 2400, "Kabir": -1200, "Meera": -1200}, (
        f"Parasailing for Priya, Kabir and Meera gave {got}. Arjun wasn't on it, so he stays at 0: take shares only from shared_by."
    )
