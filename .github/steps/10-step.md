## Step 10: Fix a bill without retyping it

<!-- Kind of why (for authors): Trade-offs: PUT replaces a whole record, PATCH changes only the fields you send -->

Kabir's ₹60,000 dinner is still sitting in Goa. Back in the group chat:

> **Priya:** 9 days, and one dinner that costs more than my villa 😑
>
> **Rohan:** One for my list, and this one can't wait: the plan has no way to *fix* a bill. You can add one, and you can list them. That's it.

### ⌨️ Activity: plan the fix

Fixing a bill is a new request, so it needs a new row in the contract. You know the three questions from step 6: which thing is it about, is it adding or changing or looking, and does it send data?

1. Your turn first: in the **What we need** table in `PLAN.md`, add a row for Priya's wish, "fix a bill". Which method, which path? Or does no method you know quite fit?

> **Kabir:** It's about *one* expense, so it needs the expense's id in the path, like a group's: `/groups/{group_id}/expenses/{expense_id}`. And I'll just send the dinner again with the right number. There's a method for that, right?
>
> **Arjun:** There is: **`PUT`**. It means "here's the whole new version, replace the old one".

`{expense_id}` is a second path parameter. FastAPI fills each one from its own spot in the URL, by name, just like `{group_id}`.

1. Check your row: `PUT` to `/groups/{group_id}/expenses/{expense_id}`, with a whole expense as the body. Change yours to match.

### ⌨️ Activity: replace a bill with PUT

Both `PUT` and anything else that fixes a bill must first *find* the bill, and say `404` if it isn't there. Write that once, as a helper function that endpoints call.

1. Add this helper, below your endpoints:

    ```python
    def find_expense(group_id: int, expense_id: int):
        if group_id not in groups:
            raise HTTPException(status_code=404, detail="Group not found")
        for expense in expenses[group_id]:
            if expense["id"] == expense_id:
                return expense
        raise HTTPException(status_code=404, detail="Expense not found")
    ```

    It can sit below the endpoints: Python only looks a function up when it's called. A `raise` inside a helper stops the endpoint that called it too. So an endpoint that calls `find_expense()` never runs another line for a missing bill: the `404` goes straight back.

1. Your turn: add `PUT /groups/{group_id}/expenses/{expense_id}`, with a function called `replace_expense()`. It takes both ids from the path and `expense: NewExpense` from the body. Find the stored bill with `find_expense()`, then replace its fields with the new ones. `record.update(expense.model_dump())` copies all four new fields into the stored dictionary and keeps its id. Return the bill.

1. Start the server. Set up the Goa trip, the five friends, the villa, and Kabir's ₹60,000 dinner, as in step 9. The dinner is expense `2`.

1. In `/docs`, `PUT` to expense `2` with only the number Kabir wants to fix: `{"amount": 6000}`. It answers `422`: `description`, `paid_by` and `shared_by` are missing.

> **Meera:** So once this is on my phone, fixing one number means typing the whole bill out again? Every name? 😩
>
> **Arjun:** With `PUT`, yes: you're replacing it, so you send all of it. What Meera wants is **`PATCH`**: "change just these fields, keep the rest".

1. Add a second row to the **What we need** table in `PLAN.md`, for Meera: `PATCH` to the same path, with only the fields that change as the body.

### ⌨️ Activity: fix just the amount with PATCH

A `PATCH` body needs every field to be optional, because you only send the ones you're changing. Each field is "its type, or `None`", with `None` as the default, like `paid_by` in step 9's filter:

```python
class ExpenseChanges(BaseModel):
    description: str | None = None
    amount: float | None = Field(default=None, gt=0)
    paid_by: str | None = None
    shared_by: list[str] | None = None
```

`amount` keeps its `gt=0` rule. With `Field`, the default goes inside it, as `default=None`.

When you send `{"amount": 6000}`, the other three arrive as `None`, because you *left them out*. You don't want to copy those `None`s over the bill. `changes.model_dump(exclude_unset=True)` gives only the fields that were actually sent: `{"amount": 6000}`.

1. Add `ExpenseChanges` next to `NewExpense`.

1. Your turn: add `PATCH /groups/{group_id}/expenses/{expense_id}`, with a function called `change_expense()` that takes `changes: ExpenseChanges`. Find the bill, update it with only the fields that were sent, and return it.

1. Saving emptied the app, so set up the Goa trip, the five, the villa and the dinner once more. Then `PATCH` expense `2` with `{"amount": 6000}`. It answers `200`, with the amount fixed and everything else as it was.

> **Priya:** ₹6,000. Thank you 🙏 And because balances are worked out from the bills, fixing this one fixes everyone's. Good call on not storing them, past us.

### ⌨️ Activity: close the back door

> **Kabir:** 🐞 **Bug report #6**
> **Try:** `PATCH` the dinner with `{"paid_by": "Rahul"}`.
> **Expected:** `422`, like adding a bill paid by Rahul.
> **I bet you get:** `200`. You guarded the front door and left the back door open 😏

1. Try it: `200`, and Rahul paid for dinner. The member check lives only in `add_expense()`.

The same check now needs to run in three places. Copying the loop three times means three places to fix next time, so move it into a helper.

1. Your turn: write `check_members(group_id, paid_by, shared_by)`. Move the loop out of `add_expense()` into it, and call it from `add_expense()` and `replace_expense()` instead.

1. In `change_expense()`, the people to check are the new ones if they were sent, and the stored ones if they weren't. `.get()` on a dictionary does exactly that: `new.get("paid_by", record["paid_by"])` gives the sent `paid_by`, or the stored one if none was sent. Your turn: call `check_members()` with those, *before* the update.

1. Saving emptied the app, so set it up again, and try Kabir's `PATCH`: `422`, `"Rahul isn't in this group"`. Fixing the amount still answers `200`.

1. Bug #6 becomes a test. Your turn: add `test_patch_stranger_is_422()` to `tests/test_expenses.py`. Add the dinner, `PATCH` it with `{"paid_by": "Rahul"}`, and assert `422`. Run your tests: all pass.

> **Meera:** Fixed in one line, and Rahul's out. Signed off ✅ Still not a balance, though 👀
>
> **Kabir:** You know I'm not done, right? 😈

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests, and your own:

    ```bash
    python -m pytest tests/test_step_10_app.py tests/test_step_10_why.py tests/test_members.py tests/test_expenses.py
    ```

    Mona's check puts bug #6 back and expects your tests to catch it.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Fix a bill with PUT or PATCH"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 11.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`PUT` gives `404` for expense 2:** saving restarted the app. Set up the trip, the five and both bills again, in that order.
- **The `PUT` body:** `record = find_expense(group_id, expense_id)`, then `record.update(expense.model_dump())`, then `return record`.
- **The `PATCH` body:** `record = find_expense(group_id, expense_id)`, `new = changes.model_dump(exclude_unset=True)`, then the member check, then `record.update(new)` and `return record`.
- **`PATCH` wiped the other fields to `null`:** you left out `exclude_unset=True`.
- **`check_members()`:** `for person in [paid_by] + shared_by:`, then the same `if` and `raise` you had in `add_expense()`.
- **`PATCH` with `{"amount": 6000}` gives `422` about members:** pass the stored names when none were sent: `new.get("shared_by", record["shared_by"])`.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%2010%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
