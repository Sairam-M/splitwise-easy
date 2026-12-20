"""Arjun's SQL playground: runs one SQL command on practice.db and shows the result as a table.

Usage:   python -m scripts.sql "SELECT * FROM bills"
Reset:   python -m scripts.sql --reset    (puts the practice data back the way it started)

practice.db is a copy of the Goa trip sheet, just for practice. Nothing you do here touches the app.
"""

import csv
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRACTICE = ROOT / "practice.db"
SHEET = ROOT / "data" / "goa-trip.csv"


def reset():
    PRACTICE.unlink(missing_ok=True)
    db = sqlite3.connect(PRACTICE)
    db.execute(
        "CREATE TABLE bills (id INTEGER PRIMARY KEY, date TEXT, description TEXT NOT NULL,"
        " paid_by TEXT NOT NULL, amount REAL NOT NULL)"
    )
    with open(SHEET, newline="", encoding="utf-8") as sheet:
        for row in csv.DictReader(sheet):
            db.execute(
                "INSERT INTO bills (id, date, description, paid_by, amount) VALUES (?, ?, ?, ?, ?)",
                (int(row["id"]), row["date"], row["description"], row["paid_by"], float(row["amount_inr"])),
            )
    db.commit()
    db.close()


def show(cursor):
    if cursor.description is None:
        print(f"Done. Rows changed: {cursor.rowcount}" if cursor.rowcount >= 0 else "Done.")
        return
    headers = [column[0] for column in cursor.description]
    rows = [["" if value is None else str(value) for value in row] for row in cursor.fetchall()]
    widths = [max(len(text) for text in column) for column in zip(headers, *rows)]
    print("  ".join(h.ljust(w) for h, w in zip(headers, widths)))
    print("  ".join("-" * w for w in widths))
    for row in rows:
        print("  ".join(v.ljust(w) for v, w in zip(row, widths)))
    print(f"({len(rows)} row{'' if len(rows) == 1 else 's'})")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return
    if sys.argv[1] == "--reset" or not PRACTICE.exists():
        reset()
        if sys.argv[1] == "--reset":
            print("practice.db is back to the original trip sheet.")
            return
    db = sqlite3.connect(PRACTICE)
    try:
        show(db.execute(sys.argv[1]))
        db.commit()
    except sqlite3.Error as error:
        print(f"SQLite says: {error}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
