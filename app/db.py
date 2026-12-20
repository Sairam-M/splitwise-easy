"""Where the trip is kept: a SQLite database in one file, trip.db.

Arjun's plumbing. Each function opens the database, runs its SQL, and closes it again.
Functions that change something call commit(): without it, the change is thrown away.
"""
import json
import os
import sqlite3

DB_FILE = os.environ.get("TRIP_DB", "trip.db")


def connect():
    """Opens the database. Each row comes back like a dictionary: row["name"]."""
    db = sqlite3.connect(DB_FILE)
    db.row_factory = sqlite3.Row
    return db


def create_tables():
    """Makes the tables, if they aren't there yet."""
    db = connect()
    db.executescript("""
        CREATE TABLE IF NOT EXISTS groups (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS members (
            group_id INTEGER NOT NULL REFERENCES groups(id),
            name TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY,
            group_id INTEGER NOT NULL REFERENCES groups(id),
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            paid_by TEXT NOT NULL,
            shared_by TEXT NOT NULL
        );
    """)
    db.close()


# Every change to the tables after create_tables(), in order. Never edit or remove one
# that has already run somewhere: add a new one at the end instead.
MIGRATIONS = [
    # 1: Priya's categories. Every bill gets one, and the old bills become "other".
    [
        "ALTER TABLE expenses ADD COLUMN category TEXT",
        "UPDATE expenses SET category = 'other'",
    ],
]


def migrate():
    """Runs the migrations this database hasn't had yet, and notes each one in user_version."""
    db = connect()
    done = db.execute("PRAGMA user_version").fetchone()[0]
    for number, commands in enumerate(MIGRATIONS, start=1):
        if number > done:
            for command in commands:
                db.execute(command)
            db.execute(f"PRAGMA user_version = {number}")
            db.commit()
    db.close()


def add_group(name):
    """Adds a group, and gives back its new id."""
    db = connect()
    cursor = db.execute("INSERT INTO groups (name) VALUES (?)", (name,))
    db.commit()
    db.close()
    return cursor.lastrowid


def find_group(group_id):
    """Gives back {"id", "name", "members"} for one group, or None if there's no such group."""
    db = connect()
    row = db.execute("SELECT id, name FROM groups WHERE id = ?", (group_id,)).fetchone()
    if row is None:
        db.close()
        return None
    members = db.execute("SELECT name FROM members WHERE group_id = ?", (group_id,)).fetchall()
    db.close()
    return {"id": row["id"], "name": row["name"], "members": [m["name"] for m in members]}


def add_member(group_id, name):
    """Adds one person to a group."""
    db = connect()
    db.execute("INSERT INTO members (group_id, name) VALUES (?, ?)", (group_id, name))
    db.commit()
    db.close()


def add_expense(group_id, expense):
    """Adds a bill (a dictionary with description, amount, paid_by, shared_by), and gives back its new id."""
    db = connect()
    cursor = db.execute(
        "INSERT INTO expenses (group_id, description, amount, paid_by, shared_by, category) VALUES (?, ?, ?, ?, ?, ?)",
        (group_id, expense["description"], expense["amount"], expense["paid_by"], json.dumps(expense["shared_by"]), expense["category"]),
    )
    db.commit()
    db.close()
    return cursor.lastrowid


def find_expense(group_id, expense_id):
    """Gives back one bill of a group as a dictionary, or None if there's no such bill."""
    db = connect()
    row = db.execute("SELECT * FROM expenses WHERE id = ? AND group_id = ?", (expense_id, group_id)).fetchone()
    db.close()
    return None if row is None else _as_expense(row)


def group_expenses(group_id):
    """Gives back a list of all of a group's bills."""
    db = connect()
    rows = db.execute("SELECT * FROM expenses WHERE group_id = ?", (group_id,)).fetchall()
    db.close()
    return [_as_expense(row) for row in rows]


def save_expense(expense_id, expense):
    """Writes a bill's four fields over the stored ones."""
    db = connect()
    db.execute(
        "UPDATE expenses SET description = ?, amount = ?, paid_by = ?, shared_by = ?, category = ? WHERE id = ?",
        (expense["description"], expense["amount"], expense["paid_by"], json.dumps(expense["shared_by"]), expense["category"], expense_id),
    )
    db.commit()
    db.close()


def _as_expense(row):
    """A table cell holds one value, so shared_by is stored as JSON text. This turns a row back into a bill."""
    expense = dict(row)
    expense["shared_by"] = json.loads(expense["shared_by"])
    del expense["group_id"]
    return expense
