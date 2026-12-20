"""Puts a category bug into the app, so step 13 can check that your tests catch it.

Mona's step 13 check loads this with `pytest -p tests.bugs_for_step_13`, with BUG set
to the name below. You never need to run it yourself.
"""

import os

import app.main as main


def forgets_the_category(group_id: int, expense: main.NewExpense):
    expense.category = "other"
    return main.add_expense(group_id, expense)


if os.environ.get("BUG") == "category_forgotten":
    main.app.add_api_route("/groups/{group_id}/expenses", forgets_the_category, methods=["POST"], status_code=201)
    main.app.router.routes.insert(0, main.app.router.routes.pop())
