"""Arjun's loader: puts his Goa sheet into the app's database, as a new group.

Usage:  python -m scripts.load_trip
It skips the row that was entered twice, using DUPLICATE_ID from your trip_facts.py.
"""

import csv
from pathlib import Path

from app import db
from trip_facts import DUPLICATE_ID

SHEET = Path(__file__).resolve().parent.parent / "data" / "goa-trip.csv"


def load(sheet=SHEET):
    """Adds the sheet as a group called "Goa trip (from the sheet)", and gives back its id."""
    db.create_tables()
    db.migrate()
    with open(sheet, newline="") as f:
        rows = [row for row in csv.DictReader(f) if int(row["id"]) != DUPLICATE_ID]
    group_id = db.add_group("Goa trip (from the sheet)")
    names = []
    for row in rows:
        for name in [row["paid_by"], *row["split_between"].split(";")]:
            if name not in names:
                names.append(name)
                db.add_member(group_id, name)
    for row in rows:
        db.add_expense(group_id, {
            "description": row["description"],
            "amount": float(row["amount_inr"]),
            "paid_by": row["paid_by"],
            "shared_by": row["split_between"].split(";"),
            "category": "other",
        })
    return group_id, len(rows)


if __name__ == "__main__":
    group_id, count = load()
    print(f"Loaded {count} bills into group {group_id}, Goa trip (from the sheet)")
