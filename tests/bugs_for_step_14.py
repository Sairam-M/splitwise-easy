"""Puts a balance bug into the app, so step 14 can check that your tests catch it.

Mona's step 14 check loads this with `pytest -p tests.bugs_for_step_14`, with BUG set
to the name below. You never need to run it yourself.
"""

import os

import app.main as main
from app.splitting import share


def forgets_the_payers_share(group_id: int):
    group = main.get_group(group_id)
    totals = {name: 0 for name in group["members"]}
    for bill in main.db.group_expenses(group_id):
        totals[bill["paid_by"]] += bill["amount"]
        for name in bill["shared_by"]:
            if name != bill["paid_by"]:
                totals[name] -= share(bill["amount"], len(bill["shared_by"]))
    return {name: round(amount, 2) for name, amount in totals.items()}


if os.environ.get("BUG") == "payer_share_forgotten":
    main.app.add_api_route("/groups/{group_id}/balances", forgets_the_payers_share, methods=["GET"])
    main.app.router.routes.insert(0, main.app.router.routes.pop())
