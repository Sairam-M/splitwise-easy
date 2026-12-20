## Step 12: Remember everything after a restart

<!-- Kind of why (for authors): Under the hood: data in memory vs on disk, and why the database row, not a Python copy, is the truth -->

Time to end the retyping for good.

> **Arjun:** Plumbing's in, as promised 🔧 It's all in `app/db.py`. Each function there runs one bit of SQL against `trip.db`. You just swap the dictionaries for my functions.
>
> **Meera:** And then a restart can't touch my ₹6,000?
>
> **Arjun:** That's the idea.

### ⌨️ Activity: read Arjun's plumbing

1. Open `app/db.py` and read it through.
    - `create_tables()` makes three tables, if they aren't there yet: `groups`, `members` (one row per person per group, with its `group_id`) and `expenses`.
    - Then one small function per job: `add_group()`, `find_group()`, `add_member()`, `add_expense()`, `find_expense()`, `group_expenses()` and `save_expense()`. Each docstring says what it takes and gives back. If you did step 11, you'll recognise every line of SQL in them.
    - The `find_` functions give back `None` when nothing matches. Saying `404` is the app's job, not the database's.
    - Every function that changes something calls `db.commit()`. Until then a change is only pending, and closing without committing throws it away.
    - A table cell holds one value, so `shared_by` is kept as JSON text, and `_as_expense()` turns it back into a list.

SQLite keeps the whole database in one file, `trip.db`, made the first time the app starts. Your `.gitignore` already leaves `*.db` files out of Git, so each copy of the app keeps its own trip.

### ⌨️ Activity: groups and members in the database

1. At the top of `app/main.py`, import Arjun's module, and make the tables when the app starts:

    ```python
    from app import db
    ```

    ```python
    app = FastAPI(title="Trip Splitwise")
    db.create_tables()
    ```

    From here on, `db.add_group(...)` means "Arjun's `add_group()`", so it can't be mixed up with your own endpoint functions.

1. Replace `create_group()` and `get_group()` with these:

    ```python
    @app.post("/groups", status_code=201)
    def create_group(group: NewGroup):
        """Creates a group, like "Goa trip"."""
        group_id = db.add_group(group.name)
        return get_group(group_id)


    @app.get("/groups/{group_id}")
    def get_group(group_id: int):
        """Shows one group and who's in it."""
        group = db.find_group(group_id)
        if group is None:
            raise HTTPException(status_code=404, detail="Group not found")
        return group
    ```

    `get_group()` still answers the same shape, `{"id", "name", "members"}`, so nothing that calls it notices the change. Until the whole file reads from the database, the expense endpoints still use the old dictionaries and will crash. That's expected while you're halfway.

1. Your turn: rewrite `add_member()`. Start with `group = get_group(group_id)`: it answers `404` for you, and `group["members"]` is the list to check for the `409`. Then store the tidied name with `db.add_member()`, and return `get_group(group_id)`.

1. Restart the server. Create the trip and add Arjun. Stop the server, start it again, and `GET /groups/1`: Arjun is still there. That's the first trip you never have to type in again.

> **Priya:** Groups remember now. Does my ₹30,000 villa?

### ⌨️ Activity: expenses in the database

1. Your turn: rewrite `find_expense()`, the helper below your endpoints. Keep the `404` for a missing group with `get_group(group_id)`, then `record = db.find_expense(group_id, expense_id)`, answer `404` if it's `None`, and return `record`.

1. In `check_members()`, take the members from the database: `members = get_group(group_id)["members"]`, and check each person against `members`. Because `get_group()` answers `404`, this also covers a missing group.

1. Your turn: rewrite `add_expense()`. Keep the member check (the old `404` check is now inside it), store the bill with `db.add_expense(group_id, expense.model_dump())`, which gives back the new id, and return `find_expense(group_id, expense_id)`.

1. Your turn: rewrite `list_expenses()`. Answer `404` for a missing group with `get_group(group_id)`, get the bills with `db.group_expenses(group_id)`, and keep the `paid_by` filter.

1. Delete `groups = {}` and `expenses = {}` from the top of the file. Then search `main.py` for `groups` and `expenses`. Apart from paths, function names and `db.` calls, none should be left.

1. Restart the server, set up the trip and the five, and add the villa. Restart again, and list the bills: the villa is still there. From here on, save as often as you like.

### ⌨️ Activity: make the fixes stick

> **Kabir:** 🐞 **Bug report #7**
> **Try:** add my ₹60,000 dinner, `PATCH` it to ₹6,000, then list the bills.
> **Expected:** ₹6,000.
> **I bet you get:** ₹60,000. Fixed on the screen, not in the app 😈

1. Try it. The `PATCH` answers `200` with ₹6,000. The list still says ₹60,000.

> **Meera:** But the PATCH *said* 6,000?

`find_expense()` reads the row and gives you a *copy* as a dictionary. `record.update(new)` changes the copy, the answer shows the copy, and the copy is gone when the request ends. The row in the database is the truth, so a change only counts once it's written there.

1. Your turn: in `change_expense()`, keep everything up to `record.update(new)`. After it, write the change with `db.save_expense(expense_id, record)`, and return `find_expense(group_id, expense_id)`, so the answer shows what's really stored.

1. `replace_expense()` has the same hole. The order there is: `find_expense()` (for the `404`), `check_members()`, then `db.save_expense(expense_id, expense.model_dump())`, and return `find_expense(group_id, expense_id)`.

1. Try Kabir's bug again: the list says ₹6,000, and still does after a restart.

1. Bug #7 becomes a test. Your turn: add `test_patch_is_saved()` to `tests/test_expenses.py`. Add the dinner, `PATCH` it to `6000`, then list the group's bills and assert the dinner's amount is `6000`. Listing reads from the database, so this catches a fix that was never saved.

1. Your tests now write to a database too. Open `tests/conftest.py`: pytest loads it before any test, and it sets `TRIP_DB` to `test.db`, so test groups never mix with the real trip. Run your tests, and `test.db` appears next to `trip.db`. It grows a little each run, and you can delete it any time.

> **Meera:** So a restart can't eat my ₹6,000 any more? Signed off ✅
>
> **Priya:** The villa *and* the dinner survive a restart. 8 days, and still no balance 👀 Oh, and I'll want a category on every bill. Just to see you sweat 😇

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests, and your own:

    ```bash
    python -m pytest tests/test_step_12_app.py tests/test_step_12_why.py tests/test_members.py tests/test_expenses.py
    ```

    Mona's check puts bug #7 back and expects your tests to catch it.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Keep the trip in SQLite"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 13.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`sqlite3.OperationalError: no such table`:** `db.create_tables()` didn't run. Call it right after `app = FastAPI(...)`.
- **`NameError: name 'groups' is not defined`:** a line still uses the old dictionary, often an `if group_id not in groups:` check. `get_group()` answers the `404` now, so call it instead.
- **`AttributeError: module 'app.db' has no attribute …`:** check the function's name in `app/db.py`.
- **`TypeError: 'NoneType' object is not subscriptable`:** a `db.find_…()` gave `None`. Answer `404` before you use it.
- **The `PATCH` still doesn't stick:** `db.save_expense()` must come *after* `record.update(new)`, with the updated `record`.
- **Starting over:** stop the server and delete `trip.db`. It's made again, empty, on the next start.

</details>
