"""Puts bug #7 back into the app, so step 12 can check that your tests catch it.

Mona's step 12 check loads this with `pytest -p tests.bugs_for_step_12`, with BUG set
to the name below. You never need to run it yourself.
"""

import os

from pydantic import BaseModel

import app.main as main


class AnyChanges(BaseModel):
    description: str | None = None
    amount: float | None = None
    paid_by: str | None = None
    shared_by: list[str] | None = None


def changes_only_the_copy(group_id: int, expense_id: int, changes: AnyChanges):
    record = main.find_expense(group_id, expense_id)
    new = changes.model_dump(exclude_unset=True)
    main.check_members(group_id, new.get("paid_by", record["paid_by"]), new.get("shared_by", record["shared_by"]))
    record.update(new)
    return record


if os.environ.get("BUG") == "patch_not_saved":
    main.app.add_api_route("/groups/{group_id}/expenses/{expense_id}", changes_only_the_copy, methods=["PATCH"])
    main.app.router.routes.insert(0, main.app.router.routes.pop())
