## Step 9: Record an expense, safely

<!-- Kind of why (for authors): Under the hood: what pydantic checks before your code runs, and what only your code can check. Trade-offs: PUT replaces a whole record, PATCH changes part of it -->

> **Arjun:** Bad news, team. Work's buried me this week 😩 I haven't touched expenses.
>
> **Priya:** 11 days 😬
>
> **Arjun:** I know, I know. You built members and tests in a few evenings, so can you take expenses too? The plan has everything you need.

You open `PLAN.md`. Kabir's "add a bill the second I pay" is a `POST` to `/groups/{group_id}/expenses`, and "show me just the bills I paid" is a `GET` to the same path, with `?paid_by=Kabir`.

### ⌨️ Activity: record an expense

1. Expenses get their own dictionary, next to `groups`: `expenses = {}`. Its keys are group ids, and each value is that group's list of expenses. In `create_group()`, start the new group's list: `expenses[group_id] = []`.

1. Add the expense shape from the plan, next to `NewMember`:

    ```python
    class NewExpense(BaseModel):
        description: str
        amount: float
        paid_by: str
        shared_by: list[str]
    ```

    `list[str]` means a list of text, like `["Arjun", "Priya"]`. Pydantic checks every item in it.

1. Your turn: add `POST /groups/{group_id}/expenses`, with `status_code=201`. Call the function `add_expense()`, and give it a docstring. It takes `group_id` from the path and `expense: NewExpense` from the body, like `add_member()`. In it:
    - Answer `404` if the group doesn't exist, like `add_member()`.
    - Give the expense an id, one more than the number of expenses the group has: `len(expenses[group_id]) + 1`.
    - Build a dictionary with the id and the expense's fields, append it to the group's expenses, and return it. `expense.model_dump()` turns the body into a plain dictionary, so `{"id": expense_id, **expense.model_dump()}` is the id plus all four fields. The `**` spreads one dictionary into another.

1. Start the server. In `/docs`, create the Goa trip and add the five friends. Then add the villa, the trip's biggest bill:

    ```json
    {"description": "Villa", "amount": 30000, "paid_by": "Priya", "shared_by": ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]}
    ```

    It answers `201`, with `"id": 1` and the four fields.

Then, of course:

> **Kabir:** 🐞 **Bug report #4**
> **Try:** add a bill with `"amount": "six thousand"`. Then one with `"amount": -6000`. Then one paid by `"Rahul"`, my cousin who wasn't even in Goa.
> **Expected:** the app says no, three times.
> **I bet you get:** at least one of them goes through 😏

Before you try them: which do you think the app already refuses, and why?

1. Try all three in `/docs`, each time changing one field of the villa's body.
    - `"six thousand"`: `422`. The detail says `amount` should be a number.
    - `-6000`: `201`. A bill of minus ₹6,000 is now in Goa.
    - `"paid_by": "Rahul"`: `201`. Rahul paid for something.

### 📖 Theory: what pydantic checks, and what it can't

Pydantic checks the body **before your code runs**. If the shape is wrong, your function is never even called: FastAPI answers `422` on its own. But it only checks the rules you give it. `amount: float` says "a number", and -6000 is a number.

You can give a field a stricter rule with `Field`:

```python
from pydantic import BaseModel, Field

amount: float = Field(gt=0)
```

`gt=0` means "greater than 0". Now a negative amount gets a `422` before your code runs, just like `"six thousand"`.

Rahul is different. `"Rahul"` is perfectly good text. Whether he's *in this group* is a fact in your data, and pydantic never sees your data. Only your code can check that.

> **Kabir:** So for Rahul, the app says… 409? He clashes with the group?
>
> **Arjun:** Nothing clashes: there's nothing stored that Rahul conflicts with. The bill just makes no sense: it names someone who isn't there. That's still **422**: "I understood your request, but I can't accept what's in it". Pydantic raises it for the shape, and we raise it ourselves for the facts only our data knows.

### ⌨️ Activity: close bug #4

1. Import `Field`, and give `amount` the rule `Field(gt=0)`.

1. Your turn: in `add_expense()`, after the `404` check, check that `paid_by` and every name in `shared_by` is a member of the group. If one isn't, raise a `422` that names them, like `"Rahul isn't in this group"`. A `for` loop over `[expense.paid_by] + expense.shared_by` covers everyone in one go.

1. Saving restarted the app, so create the Goa trip and add the five again. Then try Kabir's three bills: `422` each time, and each detail says what's wrong. The villa still answers `201`.

Kabir found it, so it becomes a test.

1. Create `tests/test_expenses.py`. Your turn: start it like `tests/test_members.py`, with a helper that makes the Goa trip *and* adds the five friends, then write three tests:
    - `test_add_an_expense()`: the villa answers `201`.
    - `test_negative_amount_is_422()`
    - `test_stranger_is_422()`: Rahul pays.

1. Run them: `python -m pytest tests/test_expenses.py`. `3 passed`.

### ⌨️ Activity: show the bills

> **Kabir:** Now my wish. Show me *just* the bills I paid. I swear I'm not the problem 😇

1. Your turn: add `GET /groups/{group_id}/expenses`, with a function called `list_expenses()`. Answer `404` for a missing group, and return the group's expenses.

1. Add the filter. `paid_by` is a query parameter, like `amount` in step 4, but this one is **optional**:

    ```python
    def list_expenses(group_id: int, paid_by: str | None = None):
    ```

    `str | None` means "text, or nothing", and `= None` makes nothing the default. So `/groups/1/expenses` arrives with `paid_by` set to `None`, and `/groups/1/expenses?paid_by=Kabir` arrives with `"Kabir"`. If `paid_by` is `None`, return every expense. If it isn't, return only the expenses whose `"paid_by"` matches it.

1. Saving emptied the app again. Create the Goa trip, add the five, and add two bills: the villa, and Kabir's dinner. Kabir's typing, so he enters the dinner as `"amount": 60000` instead of `6000`. Then open http://127.0.0.1:8000/groups/1/expenses?paid_by=Kabir: only the dinner. Without `?paid_by=Kabir`, both bills.

> **Priya:** Kabir. ₹60,000 for dinner? 😐
>
> **Kabir:** …remember when you said that was hypothetical? 😶
>
> **Priya:** Fix it. Before anyone sees a balance.

### ⌨️ Activity: fix a bill

Fixing a bill needs something new: a way to reach *one* expense. The plan doesn't have it yet. Expenses have ids, so it's one more path parameter, `/groups/{group_id}/expenses/{expense_id}`.

> **Kabir:** I'll just send the dinner again with the right number. That's what `PUT` is for, right?
>
> **Arjun:** Right: **`PUT`** means "here's the whole new version, replace the old one".

1. Add the new row to the contract in `PLAN.md`: `PUT` to `/groups/{group_id}/expenses/{expense_id}`, with a whole expense as the body.

1. Add a helper that finds one expense, below your endpoints. It answers `404` for a group or an expense that isn't there:

    ```python
    def find_expense(group_id: int, expense_id: int):
        if group_id not in groups:
            raise HTTPException(status_code=404, detail="Group not found")
        for expense in expenses[group_id]:
            if expense["id"] == expense_id:
                return expense
        raise HTTPException(status_code=404, detail="Expense not found")
    ```

1. Add the `PUT` endpoint. `expense.model_dump()` gives the four new fields, and `record.update()` copies them into the stored expense, keeping its id:

    ```python
    @app.put("/groups/{group_id}/expenses/{expense_id}")
    def replace_expense(group_id: int, expense_id: int, expense: NewExpense):
        """Replaces a whole expense."""
        record = find_expense(group_id, expense_id)
        record.update(expense.model_dump())
        return record
    ```

1. Saving emptied the app again, so set up the Goa trip, the five and Kabir's ₹60,000 dinner (expense 2, after the villa). Then, in `/docs`, `PUT` to expense `2` with only the number Kabir wants to fix: `{"amount": 6000}`. It answers `422`: `description`, `paid_by` and `shared_by` are missing.

> **Meera:** So to fix one number, I have to type the whole bill out again? Every name? On my phone? 😩
>
> **Arjun:** With `PUT`, yes: you're replacing it, so you send all of it. What Meera wants is **`PATCH`**: "change just these fields, keep the rest".

A `PATCH` body needs every field to be optional, because you only send the ones you're changing:

```python
class ExpenseChanges(BaseModel):
    description: str | None = None
    amount: float | None = Field(default=None, gt=0)
    paid_by: str | None = None
    shared_by: list[str] | None = None
```

When you send `{"amount": 6000}`, the other three are `None`. But `None` isn't a change, it's "not sent". `changes.model_dump(exclude_unset=True)` gives only the fields that were actually sent: `{"amount": 6000}`.

1. Add `ExpenseChanges`, and a `PATCH` row to the contract in `PLAN.md`.

1. Your turn: add `PATCH /groups/{group_id}/expenses/{expense_id}`, with a function called `change_expense()` that takes `changes: ExpenseChanges`. Find the expense with `find_expense()`, update it with only the fields that were sent, and return it.

1. Saving emptied the app, so set up the dinner once more. Then `PATCH` expense `2` with `{"amount": 6000}`. It answers `200`, with the amount fixed and everything else as it was.

> **Priya:** ₹6,000. Thank you 🙏
>
> **Meera:** And I can fix a typo from my phone. Now *that's* an app.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests, and your own:

    ```bash
    python -m pytest tests/test_step_09_app.py tests/test_step_09_why.py tests/test_members.py tests/test_expenses.py
    ```

    Like in step 8, Mona's check puts bug #4 back, one half at a time, and expects your tests to catch it.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Record, list and fix expenses safely"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 10.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`KeyError` on `expenses[...]`:** `create_group()` isn't starting the group's list with `expenses[group_id] = []`.
- **Building the stored expense:** `bills = expenses[group_id]`, then `record = {"id": len(bills) + 1, **expense.model_dump()}`, `bills.append(record)`, `return record`.
- **The member check:** `for person in [expense.paid_by] + expense.shared_by:` then `if person not in groups[group_id]["members"]:` raise the `422` with `detail=f"{person} isn't in this group"`.
- **The filter:** `if paid_by is None: return expenses[group_id]`, then `return [e for e in expenses[group_id] if e["paid_by"] == paid_by]`.
- **The `PATCH` body:** `record = find_expense(group_id, expense_id)`, `record.update(changes.model_dump(exclude_unset=True))`, `return record`.
- **`PATCH` wiped the other fields to `null`:** you left out `exclude_unset=True`.
- **`NameError: name 'Field' is not defined`:** change the import to `from pydantic import BaseModel, Field`.
- **Your test gets `422` for the villa:** your helper must add the five friends first, or the member check rejects them.

</details>
