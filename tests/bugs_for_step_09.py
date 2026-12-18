"""Puts one of Kabir's expense bugs back into the app, so step 9 can check that your tests catch it.

Mona's step 9 check loads this with `pytest -p tests.bugs_for_step_09`, with BUG set
to one of the names below. You never need to run it yourself.
"""

import os

from fastapi import HTTPException
from pydantic import BaseModel

import app.main as main


class AnyAmount(BaseModel):
    description: str
    amount: float
    paid_by: str
    shared_by: list[str]


def record(group_id, expense):
    if group_id not in main.groups:
        raise HTTPException(status_code=404, detail="Group not found")
    expenses = main.groups[group_id].setdefault("expenses", [])
    saved = {"id": len(expenses) + 1, **expense.model_dump()}
    expenses.append(saved)
    return saved


def takes_a_negative_amount(group_id: int, expense: AnyAmount):
    members = main.groups.get(group_id, {}).get("members", [])
    for person in [expense.paid_by] + expense.shared_by:
        if person not in members:
            raise HTTPException(status_code=422, detail=f"{person} isn't in this group")
    return record(group_id, expense)


def takes_a_stranger(group_id: int, expense: AnyAmount):
    if expense.amount <= 0:
        raise HTTPException(status_code=422, detail="amount must be more than 0")
    return record(group_id, expense)


BUGS = {
    "negative_amount": takes_a_negative_amount,
    "stranger": takes_a_stranger,
}

bug = os.environ.get("BUG")
if bug in BUGS:
    main.app.add_api_route("/groups/{group_id}/expenses", BUGS[bug], methods=["POST"], status_code=201)
    main.app.router.routes.insert(0, main.app.router.routes.pop())
