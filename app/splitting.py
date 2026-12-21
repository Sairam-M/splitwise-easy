"""Arjun's splitting logic, shared by his script and the app."""


def share(amount, people):
    """Each person's share of an expense split equally."""
    return amount / people


def balances(members, expenses):
    """What each member is owed (positive) or owes (negative), rounded to 2 places."""
    totals = {name: 0 for name in members}
    for bill in expenses:
        totals[bill["paid_by"]] += bill["amount"]
        for name in bill["shared_by"]:
            totals[name] -= share(bill["amount"], len(bill["shared_by"]))
    return {name: round(amount, 2) for name, amount in totals.items()}


def settle_up(owed):
    """Who pays whom, so everyone ends at zero: the biggest debt pays the biggest credit, again and again."""
    left = dict(owed)
    payments = []
    while left:
        debtor = min(left, key=left.get)
        creditor = max(left, key=left.get)
        amount = round(min(-left[debtor], left[creditor]), 2)
        if amount < 0.01:
            break
        payments.append({"from": debtor, "to": creditor, "amount": amount})
        left[debtor] += amount
        left[creditor] -= amount
    return payments
