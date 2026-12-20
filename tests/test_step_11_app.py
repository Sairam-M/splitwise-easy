"""Step 11: the SQL the app needs, practised in sql_basics.py.

Skipping this step? Commit an empty file called skip-sql-basics at the top of the repository.
"""

import importlib
import sqlite3
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

SKIPPED = (ROOT / "skip-sql-basics").exists()
pytestmark = pytest.mark.skipif(SKIPPED, reason="SQL basics skipped (skip-sql-basics is in the repository).")

NAMES = ["CREATE_GROUPS", "ADD_GROUP", "GROUP_BY_ID", "RENAME_GROUP", "ADD_NOTE_COLUMN"]


def answers():
    import sql_basics

    importlib.reload(sql_basics)
    for name in NAMES:
        value = getattr(sql_basics, name, None)
        assert value is not None, f"Fill in {name} in sql_basics.py (or skip the step with a skip-sql-basics file)."
        assert isinstance(value, str), f"{name} should be one SQL command in quotes, like \"SELECT ...\"."
    return sql_basics


def practice_db():
    sql = answers()
    db = sqlite3.connect(":memory:")
    try:
        db.execute(sql.CREATE_GROUPS)
    except sqlite3.Error as error:
        pytest.fail(f"CREATE_GROUPS didn't run: {error}")
    return db, sql


def run(db, name, sql_text, values=()):
    try:
        return db.execute(sql_text, values)
    except sqlite3.ProgrammingError as error:
        pytest.fail(f"{name} needs one ? for each value. SQLite said: {error}")
    except sqlite3.Error as error:
        pytest.fail(f"{name} didn't run: {error}")


def test_the_table_has_id_and_name():
    db, _ = practice_db()
    columns = [row[1] for row in db.execute("PRAGMA table_info(groups)")]
    assert columns == ["id", "name"], f"The groups table has the columns {columns}. Expected id and name."


def test_adding_a_group_fills_in_its_id():
    db, sql = practice_db()
    first = run(db, "ADD_GROUP", sql.ADD_GROUP, ("Goa trip",)).lastrowid
    second = run(db, "ADD_GROUP", sql.ADD_GROUP, ("Flat",)).lastrowid
    rows = db.execute("SELECT id, name FROM groups").fetchall()
    assert rows == [(1, "Goa trip"), (2, "Flat")], (
        f"After adding Goa trip and Flat, the table holds {rows}. Is id an INTEGER PRIMARY KEY?"
    )
    assert (first, second) == (1, 2)


def test_reading_one_group():
    db, sql = practice_db()
    db.executemany("INSERT INTO groups (name) VALUES (?)", [("Goa trip",), ("Flat",)])
    row = run(db, "GROUP_BY_ID", sql.GROUP_BY_ID, (2,)).fetchone()
    assert row == (2, "Flat"), f"GROUP_BY_ID with id 2 gave {row}. Expected (2, 'Flat'): the id and the name."


def test_renaming_a_group():
    db, sql = practice_db()
    db.executemany("INSERT INTO groups (name) VALUES (?)", [("Goa trip",), ("Flat",)])
    run(db, "RENAME_GROUP", sql.RENAME_GROUP, ("Goa 2026", 1))
    rows = db.execute("SELECT id, name FROM groups").fetchall()
    assert rows[0] == (1, "Goa 2026"), f"After renaming group 1, the table holds {rows}."


def test_adding_a_column():
    db, sql = practice_db()
    db.execute("INSERT INTO groups (name) VALUES (?)", ("Goa trip",))
    run(db, "ADD_NOTE_COLUMN", sql.ADD_NOTE_COLUMN)
    columns = [row[1] for row in db.execute("PRAGMA table_info(groups)")]
    assert columns == ["id", "name", "note"], f"After ADD_NOTE_COLUMN, the columns are {columns}."
    assert db.execute("SELECT name FROM groups").fetchall() == [("Goa trip",)], "Adding a column should keep the rows."
