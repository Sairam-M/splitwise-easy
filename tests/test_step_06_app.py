"""Step 6: every wish in PLAN.md has its request, matching the group's contract."""

import re
from pathlib import Path

PLAN = Path(__file__).resolve().parent.parent / "PLAN.md"

CONTRACT = [
    ("POST", "/groups", "Keep the flat separate (make a group)"),
    ("POST", "/groups/{group_id}/members", "Put people in a group"),
    ("GET", "/groups/{group_id}", "See who's in a group"),
    ("POST", "/groups/{group_id}/expenses", "Add a bill"),
    ("GET", "/groups/{group_id}/expenses", "Show me just the bills I paid"),
    ("GET", "/groups/{group_id}/balances", "See what I owe"),
]


def rows():
    """Each table row in PLAN.md as (method, path), without backticks or query strings."""
    found = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [c.strip().strip("`").strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        method, path = cells[2].upper(), cells[3].split("?")[0].strip().rstrip("/")
        if method in {"GET", "POST", "PUT", "PATCH", "DELETE"}:
            found.append((method, path))
    return found


def test_every_wish_has_its_request():
    planned = rows()
    for method, path, wish in CONTRACT:
        assert (method, path) in planned, (
            f'"{wish}" should be {method} {path}, but PLAN.md has no such row. '
            "Check the Method and Path columns against the group's contract."
        )


def test_your_own_wish_is_in_the_plan():
    text = PLAN.read_text(encoding="utf-8")
    you = [line for line in text.splitlines() if re.search(r"\|\s*You\s*\|", line)]
    assert you and you[0].strip().strip("|").split("|")[0].strip(), (
        "Add a wish of your own in the You row of the What we need table."
    )
