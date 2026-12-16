"""Step 6 why: a path picks out a thing, a query string narrows a list, the method is the verb, and balances are worked out."""

import re
from pathlib import Path

PLAN = Path(__file__).resolve().parent.parent / "PLAN.md"


def planned_requests():
    found = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [c.strip().strip("`").strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[2].upper() in {"GET", "POST", "PUT", "PATCH", "DELETE"}:
            found.append((cells[2].upper(), cells[3]))
    return found


def test_a_path_picks_out_one_group():
    for method, path in planned_requests():
        assert not re.search(r"[?&]id=", path), (
            f"{method} {path} picks out a group with a query string. "
            "A query string narrows a list down; the path says which thing: /groups/{group_id}."
        )


def test_the_method_is_the_verb():
    for method, path in planned_requests():
        words = re.split(r"[/?{}_=&]+", path.lower())
        verbs = [w for w in words if re.match(r"^(add|get|create|show|list|make|delete|update)", w)]
        assert not verbs, (
            f"{method} {path} has a verb in its path ({verbs[0]}). "
            "The method already says the action: POST adds, GET looks."
        )


def test_balances_are_worked_out_not_stored():
    for method, path in planned_requests():
        assert not ("balance" in path and method != "GET"), (
            f"{method} {path} would store a balance. Balances are worked out from the expenses, "
            "so they can never be out of date: only GET them."
        )
