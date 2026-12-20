"""Step 13 why: a migration runs once per database, its number is recorded, and old history stays as it was."""

import sqlite3

from tests.test_step_13_app import OLD_DB, ROOT, back_to_test_db, make_old_database, start_app


def test_a_restart_doesnt_run_it_again():
    make_old_database()
    try:
        start_app(OLD_DB)
        client = start_app(OLD_DB)
        bills = client.get("/groups/1/expenses")
        assert bills.status_code == 200, (
            f"After a second restart, listing bills answered {bills.status_code} {bills.text}. "
            "migrate() should skip a migration whose number is already in user_version."
        )
        db = sqlite3.connect(OLD_DB)
        version = db.execute("PRAGMA user_version").fetchone()[0]
        db.close()
        assert version == 1, f"After two restarts, user_version is {version}. Migration 1 should be recorded once, as 1."
    finally:
        back_to_test_db()
        OLD_DB.unlink(missing_ok=True)


def test_a_new_database_ends_up_the_same():
    fresh = ROOT / "fresh-trip-for-tests.db"
    fresh.unlink(missing_ok=True)
    try:
        start_app(fresh)
        db = sqlite3.connect(fresh)
        columns = [row[1] for row in db.execute("PRAGMA table_info(expenses)")]
        version = db.execute("PRAGMA user_version").fetchone()[0]
        db.close()
        assert columns.count("category") == 1 and version == 1, (
            f"A brand-new database has expenses columns {columns} and user_version {version}. "
            "Keep create_tables() as it was, and let migration 1 add the column there too."
        )
    finally:
        back_to_test_db()
        fresh.unlink(missing_ok=True)


def test_old_bills_keep_their_money():
    make_old_database()
    try:
        client = start_app(OLD_DB)
        villa = client.get("/groups/1/expenses").json()[0]
        assert villa["amount"] == 30000 and villa["paid_by"] == "Priya", f"The old villa came back as {villa}."
        assert villa.get("category") == "other", f"The old villa's category is {villa.get('category')!r}. The migration should mark old bills \"other\"."
    finally:
        back_to_test_db()
        OLD_DB.unlink(missing_ok=True)
