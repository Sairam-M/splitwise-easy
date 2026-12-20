"""Step 12 why: the database row is the truth, and values go into SQL through ? placeholders."""

import os
import sqlite3

from tests.test_step_12_app import goa_with_dinner, restart, run_your_tests


def test_an_apostrophe_is_just_text():
    client = restart()
    response = client.post("/groups", json={"name": "Priya's flat"})
    assert response.status_code == 201, (
        f"Creating \"Priya's flat\" answered {response.status_code}. Put values into SQL with ? placeholders, "
        "never with an f-string."
    )
    group_id = response.json()["id"]
    name = restart().get(f"/groups/{group_id}").json().get("name")
    assert name == "Priya's flat", f"After a restart, the group is called {name!r}."


def test_put_saves_the_whole_bill():
    group_id, expense_id = goa_with_dinner(restart())
    whole = {"description": "Dinner at the beach shack", "amount": 6000, "paid_by": "Kabir", "shared_by": ["Kabir", "Meera"]}
    restart().put(f"/groups/{group_id}/expenses/{expense_id}", json=whole)
    db = sqlite3.connect(os.environ["TRIP_DB"])
    row = db.execute("SELECT description, amount FROM expenses WHERE id = ?", (expense_id,)).fetchone()
    db.close()
    assert row == ("Dinner at the beach shack", 6000), f"After the PUT, the expenses table holds {row}. PUT must save too, with db.save_expense()."
    bills = restart().get(f"/groups/{group_id}/expenses").json()
    assert len(bills) == 1, f"After the PUT and a restart, the group's bills are {bills}."
    bill = bills[0]
    assert bill["shared_by"] == ["Kabir", "Meera"], f"After the PUT and a restart, shared_by is {bill['shared_by']}."


def test_missing_things_are_still_404():
    client = restart()
    assert client.get("/groups/99999").status_code == 404, "GET /groups/99999 should still be 404."
    group_id, _ = goa_with_dinner(client)
    response = client.patch(f"/groups/{group_id}/expenses/99999", json={"amount": 6000})
    assert response.status_code == 404, f"Fixing bill 99999 answered {response.status_code}. It doesn't exist."


def test_your_tests_catch_bug_7():
    code, _ = run_your_tests("patch_not_saved")
    assert code != 0, (
        "Bug #7 is back (PATCH changes only the Python copy and never saves it), but all your tests still pass. "
        "Add a test to tests/test_expenses.py that PATCHes the dinner, then lists the bills and checks the amount."
    )
