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


def section(title):
    text = PLAN.read_text(encoding="utf-8")
    match = re.search(rf"## {title}\n(.*?)(\n## |\Z)", text, re.S)
    return match.group(1) if match else ""


def test_the_plan_says_balances_are_worked_out():
    things = section("Things").lower()
    lines = [line for line in things.splitlines() if "balance" in line]
    assert lines, "Add Balance to the Things list in PLAN.md, with what it holds."
    assert any("work" in line or "calculat" in line for line in lines), (
        "In Things, mark Balance as worked out (calculated), not stored. Why? Think of Priya's ₹60,000 typo."
    )


def test_open_questions_are_parked():
    questions = [line for line in section("Open questions").splitlines() if line.strip("-* \t")]
    assert questions, "Write Rohan's two questions under Open questions in PLAN.md, so they get answered later."
