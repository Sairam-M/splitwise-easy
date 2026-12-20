"""Step 11 why: values go in through ? placeholders, and WHERE picks the rows a command touches."""

import sqlite3

import pytest

from tests.test_step_11_app import ROOT, practice_db, run

SKIPPED = (ROOT / "skip-sql-basics").exists()
pytestmark = pytest.mark.skipif(SKIPPED, reason="SQL basics skipped (skip-sql-basics is in the repository).")


def test_an_apostrophe_is_just_text():
    db, sql = practice_db()
    run(db, "ADD_GROUP", sql.ADD_GROUP, ("Priya's flat",))
    rows = db.execute("SELECT name FROM groups").fetchall()
    assert rows == [("Priya's flat",)], f"Adding \"Priya's flat\" left {rows}. Put the name in with a ?, not inside the SQL text."


def test_the_name_isnt_typed_in():
    db, sql = practice_db()
    run(db, "ADD_GROUP", sql.ADD_GROUP, ("Office lunch",))
    rows = db.execute("SELECT name FROM groups").fetchall()
    assert rows == [("Office lunch",)], f"ADD_GROUP with 'Office lunch' added {rows}. The name should come from the ?, not be typed into the SQL."


def test_a_name_cant_be_empty():
    db, _ = practice_db()
    try:
        db.execute("INSERT INTO groups (name) VALUES (NULL)")
    except sqlite3.IntegrityError:
        return
    pytest.fail("A group with no name was accepted. Is name TEXT NOT NULL in CREATE_GROUPS?")


def test_rename_touches_only_one_group():
    db, sql = practice_db()
    db.executemany("INSERT INTO groups (name) VALUES (?)", [("Goa trip",), ("Flat",)])
    run(db, "RENAME_GROUP", sql.RENAME_GROUP, ("Goa 2026", 1))
    rows = db.execute("SELECT id, name FROM groups").fetchall()
    assert rows == [(1, "Goa 2026"), (2, "Flat")], (
        f"Renaming group 1 left {rows}. Without WHERE id = ?, an UPDATE changes every row."
    )


def test_reading_picks_by_the_id_you_give():
    db, sql = practice_db()
    db.executemany("INSERT INTO groups (name) VALUES (?)", [("Goa trip",), ("Flat",)])
    rows = [run(db, "GROUP_BY_ID", sql.GROUP_BY_ID, (i,)).fetchone() for i in (1, 2, 3)]
    assert rows == [(1, "Goa trip"), (2, "Flat"), None], (
        f"GROUP_BY_ID for ids 1, 2 and 3 gave {rows}. It should pick the row WHERE id = ?, and find nothing for 3."
    )
