"""Puts bug #6 back into the app, so step 10 can check that your tests catch it.

Mona's step 10 check loads this with `pytest -p tests.bugs_for_step_10`, with BUG set
to the name below. You never need to run it yourself.
"""

import os

from fastapi import HTTPException
from pydantic import BaseModel

import app.main as main


class AnyChanges(BaseModel):
    description: str | None = None
    amount: float | None = None
    paid_by: str | None = None
    shared_by: list[str] | None = None


def lets_a_stranger_in_through_patch(group_id: int, expense_id: int, changes: AnyChanges):
    for expense in main.expenses.get(group_id, []):
        if expense["id"] == expense_id:
            expense.update(changes.model_dump(exclude_unset=True))
            return expense
    raise HTTPException(status_code=404, detail="Expense not found")


if os.environ.get("BUG") == "patch_stranger":
    main.app.add_api_route("/groups/{group_id}/expenses/{expense_id}", lets_a_stranger_in_through_patch, methods=["PATCH"])
    main.app.router.routes.insert(0, main.app.router.routes.pop())
