## Step 9: Record an expense, safely

<!-- Kind of why (for authors): Under the hood: what pydantic checks before your code runs, and what only your code can check -->

Back in the group chat:

> **Arjun:** Bad news, team. Work's buried me this week 😩 I haven't touched expenses.
>
> **Priya:** 10 days 😬
>
> **Arjun:** I know, I know. You built members and tests in a few evenings, so can you take expenses too? The plan has everything you need.

You open `PLAN.md`. Kabir's "add a bill the second I pay" is a `POST` to `/groups/{group_id}/expenses`, and "show me just the bills I paid" is a `GET` to the same path, with `?paid_by=Kabir`.

### ⌨️ Activity: record an expense

1. Expenses get their own dictionary, next to `groups`: `expenses = {}`. Its keys are group ids, and each value is that group's list of expenses. In `create_group()`, start the new group's list: `expenses[group_id] = []`.

1. Your turn: write the `NewExpense` shape, next to `NewMember`. You already designed it: it's the Expense row under **Things** in `PLAN.md`. Pick a type for each field. "Who shares it" is several names, and `list[str]` means a list of text, like `["Arjun", "Priya"]`. Pydantic checks every item in it.

    <details>
    <summary>Compare with the group's shape</summary><br/>

    ```python
    class NewExpense(BaseModel):
        description: str
        amount: float
        paid_by: str
        shared_by: list[str]
    ```

    </details>

1. Your turn: add `POST /groups/{group_id}/expenses`, with `status_code=201`. Call the function `add_expense()`, and give it a docstring. It takes `group_id` from the path and `expense: NewExpense` from the body, like `add_member()`. In it:
    - Answer `404` if the group doesn't exist, like `add_member()`.
    - Turn the body into a plain dictionary with `record = expense.model_dump()`. It holds the four fields.
    - Give it an id, one more than the number of expenses the group has: `record["id"] = len(expenses[group_id]) + 1`.
    - Append `record` to the group's list, and return it.

1. Start the server. In `/docs`, create the Goa trip and add the five friends. Then add the villa, the trip's biggest bill:

    ```json
    {"description": "Villa", "amount": 30000, "paid_by": "Priya", "shared_by": ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]}
    ```

    It answers `201`, with the four fields and `"id": 1`.

Then, of course:

> **Kabir:** 🐞 **Bug report #5**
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

Rahul is different. `"Rahul"` is perfectly good text. Whether he's *in this group* is a fact in your data, and pydantic never sees your data. Only your code can check that. But what should it answer? Pick your code first: 404, 409, 422, or does none quite fit?

> **Kabir:** 409? He clashes with the group?
>
> **Arjun:** Nothing clashes: there's nothing stored that Rahul conflicts with. The bill just makes no sense: it names someone who isn't there. That's still **422**: "I understood your request, but I can't accept what's in it". Pydantic raises it for the shape, and we raise it ourselves for the facts only our data knows.

### ⌨️ Activity: close bug #5

1. Import `Field`, and give `amount` the rule `Field(gt=0)`.

1. Your turn: in `add_expense()`, after the `404` check, check that `paid_by` and every name in `shared_by` is a member of the group. If one isn't, raise a `422` that names them, like `"Rahul isn't in this group"`. A `for` loop over `[expense.paid_by] + expense.shared_by` covers everyone in one go.

1. Saving restarted the app, so create the Goa trip and add the five again. Then try Kabir's three bills: `422` each time, and each detail says what's wrong. The villa still answers `201`.

> **Rohan:** One for my list: what if someone types `"kabir"` in a bill, all small? Step 8 taught the app that's Kabir, but this check wants the name exactly as stored.
>
> **Arjun:** Good catch. Not needed to settle Goa, so park it.

1. Under **Open questions** in `PLAN.md`, add Rohan's question.

Kabir found bug #5, so it becomes a test.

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

    `str | None` means "text, or nothing", and `= None` makes nothing the default. So `/groups/1/expenses` arrives with `paid_by` set to `None`, and `/groups/1/expenses?paid_by=Kabir` arrives with `"Kabir"`.

1. Your turn: if `paid_by` is `None`, return every expense. If it isn't, build a new list with only the expenses whose `"paid_by"` matches, and return that.

Kabir posts his bill in the chat for you to add:

> **Kabir:** Dinner at the beach shack: 60000, paid by me, shared by all five 🍤

1. Saving emptied the app again. Create the Goa trip, add the five, and add two bills: the villa, then Kabir's dinner, exactly as he posted it:

    ```json
    {"description": "Dinner at the beach shack", "amount": 60000, "paid_by": "Kabir", "shared_by": ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]}
    ```

1. Open http://127.0.0.1:8000/groups/1/expenses?paid_by=Kabir: only the dinner. Without `?paid_by=Kabir`, both bills.

> **Priya:** Wait. *Sixty* thousand? For dinner? Kabir. That was ₹6,000.
>
> **Kabir:** …remember when I asked if that was hypothetical? 😶
>
> **Priya:** Fix it. Before anyone sees a balance.

That's next. For now, push what you've built.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests, and your own:

    ```bash
    python -m pytest tests/test_step_09_app.py tests/test_step_09_why.py tests/test_members.py tests/test_expenses.py
    ```

    Like in step 8, Mona's check puts bug #5 back, one half at a time, and expects your tests to catch it.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Record and list expenses safely"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 10.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`405 Method Not Allowed` on an endpoint you just added:** the server didn't pick up your last save, so it still has the old routes. Save `app/main.py` again, and watch the terminal for the reload.
- **`KeyError` on `expenses[...]`:** `create_group()` isn't starting the group's list with `expenses[group_id] = []`.
- **Building the stored expense:** `record = expense.model_dump()`, `record["id"] = len(expenses[group_id]) + 1`, `expenses[group_id].append(record)`, `return record`.
- **The member check:** `for person in [expense.paid_by] + expense.shared_by:` then `if person not in groups[group_id]["members"]:` raise the `422` with `detail=f"{person} isn't in this group"`.
- **The filter:** if `paid_by is None`, return `expenses[group_id]`. Otherwise start `mine = []`, loop over `expenses[group_id]`, append each expense whose `["paid_by"] == paid_by`, and return `mine`.
- **`NameError: name 'Field' is not defined`:** change the import to `from pydantic import BaseModel, Field`.
- **Your test gets `422` for the villa:** your helper must add the five friends first, or the member check rejects them.
- **A name gets `422` though they're in the group:** the bill must use the name exactly as it's stored, like `"Kabir"`.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%209%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
