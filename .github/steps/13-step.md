## Step 13: Add a category without losing data

<!-- Kind of why (for authors): Under the hood: what a migration records, and why every copy of a database needs the same change exactly once -->

The trip survives restarts now, and Priya wasn't joking about the categories.

> **Priya:** 7 days ⏳ And now my wish: a category on every bill. Food, travel, fun. I want to see where the money actually went 🍤✈️🪂
>
> **Arjun:** Easy, it's one more column. Add it to the table, and I'll pull your change tonight.

### ⌨️ Activity: add the column the obvious way

1. In `app/main.py`, give bills a category. In `NewExpense`, add `category: str = "other"`: a default, so bills sent without one still work. In `ExpenseChanges`, add `category: str | None = None`, like the other fields.

1. In `app/db.py`, add the column to the table. In `create_tables()`, add `category TEXT` after `shared_by TEXT NOT NULL` in the `expenses` table (with a comma after `NOT NULL`).

1. Your turn: in `db.py`, store the category too. In `add_expense()`, add `category` to the `INSERT`'s columns, one more `?`, and `expense["category"]` at the end of the values. In `save_expense()`, add `category = ?` to the `UPDATE`'s `SET`, and `expense["category"]` to the values, just before the id.

1. Start the server, and add a bill to the Goa trip you kept from step 12, with `"category": "food"`. It answers `500`. The terminal ends with:

    ```
    sqlite3.OperationalError: table expenses has no column named category
    ```

    If you get `404 Group not found`, list your groups with `GET /groups/1`, `/groups/2`… and use the Goa trip's id.

    If it worked, your `trip.db` was brand new, so it got the column. Stop the server and delete `trip.db` now: you'll rebuild it the old way below. Arjun's isn't brand new, so read on.

> **Arjun:** When I pull this tonight, my `trip.db` is from last week. Bet mine crashes too 😬
>
> **Meera:** Just delete the file and start fresh? My ₹6,000 goes with it. No thanks 🙅‍♀️

### 📖 Theory: what a migration is

`create_tables()` says `CREATE TABLE IF NOT EXISTS`. Your `trip.db` already has an `expenses` table, so SQLite skips the whole command, including your new column. Changing `create_tables()` only changes *new* databases.

Deleting `trip.db` would "fix" it, by throwing the trip away, which is what step 12 ended. And yours isn't the only database. Once an app is live, everyone who uses it shares one database on a server. But the same code also runs on Arjun's laptop and in your tests, and each of those has its own database, with its own bills. A bill you add never shows up in Arjun's. What has to match is the tables, because the code is the same. So each database needs the same change, exactly once, and keeps its own rows.

That's a **migration**: a numbered change to the tables, like `ALTER TABLE groups ADD COLUMN currency TEXT`, plus any `UPDATE` that fills in the old rows. Each database remembers how many migrations it has had, so on every start the app runs only the ones it's missing.

SQLite has a spot for that number built into every database file: `PRAGMA user_version`. (`PRAGMA` is SQLite's word for reading or changing a setting of the database itself.) It starts at `0`. Tools like Alembic or Django keep the same record in a small table of their own, and they're doing the same job.

`create_tables()` stays as the very first version of the tables, forever. Every change after it goes in a new migration at the end of the list, and a migration that has run anywhere is never edited again.

### ⌨️ Activity: write migration 1

1. Stop the server with `Ctrl+C`. In `create_tables()`, take `category TEXT` back out, so the table is exactly as it was. Leave your `add_expense()` and `save_expense()` changes in.

1. Add this to `db.py`, below `create_tables()`:

    ```python
    # Every change to the tables after create_tables(), in order. Never edit or remove one
    # that has already run somewhere: add a new one at the end instead.
    MIGRATIONS = [
        # 1: Priya's categories. Every bill gets one, and the old bills become "other".
        [
            None,
            None,
        ],
    ]


    def migrate():
        """Runs the migrations this database hasn't had yet, and notes each one in user_version."""
        db = connect()
        done = db.execute("PRAGMA user_version").fetchone()[0]
        for number, commands in enumerate(MIGRATIONS, start=1):
            if number > done:
                for command in commands:
                    db.execute(command)
                db.execute(f"PRAGMA user_version = {number}")
                db.commit()
        db.close()
    ```

    `migrate()` reads the database's number. Then it walks through the list. `enumerate` hands you each item with its position, `(1, first), (2, second)…`, starting at 1 because of `start=1`. It runs each migration with a bigger number than that, writing the new number after each. `PRAGMA` doesn't take `?` placeholders, so the number goes in with an f-string. That's safe here: it's our own counter, never something a person typed.

1. Your turn: replace the two `None`s with migration 1's commands, as strings: the `ALTER TABLE` that adds a `category TEXT` column to `expenses`, then an `UPDATE` that sets `category` to `'other'` on every old bill. Here, every row is exactly what you want, so no `WHERE`.

1. In `main.py`, call `db.migrate()` right after `db.create_tables()`.

1. Restart the server, and list the Goa trip's bills: your old bills are all there, each with `"category": "other"`. Add a dinner with `"category": "food"`: `201`.

> **Kabir:** Restart it again. Bet it tries to add the column twice and blows up with "duplicate column name" 😏

1. Restart the server once more, and list the bills. No error. Check the number in the shell: from your project folder, run `python`, and type each line after `>>>`:

    ```python
    >>> import sqlite3
    >>> sqlite3.connect("trip.db").execute("PRAGMA user_version").fetchone()
    (1,)
    ```

    The database says it has had migration 1, so `migrate()` skipped it. Kabir loses this one. Type `exit()`.

1. Add `category` to the Expense line under **Things** in `PLAN.md`.

### 📖 Theory: the same number on a real project

Here, the app runs its migrations when it starts. On bigger projects that's often the job of a **CI/CD pipeline**: scripts that test your code on every push, then put it live. Say you push the category code and migration 1 together:

1. The pipeline runs the missing migrations on a test database, then runs the tests.
1. If they pass, it does the same on the live database: the number there is `0`, so it runs migration 1.
1. Only then does it start the new code.

If the new code started first, every new bill would fail with the error you saw earlier. And because each database knows its own number, the pipeline can check it on every deploy, and nobody has to remember which changes the live database has had.

Some companies do this with a ticket instead. The change gets the next number, its SQL is saved in the repo with the code, and a database administrator runs it. It's the same idea, with a person doing the pipeline's job.

### ⌨️ Activity: test it

1. Your turn: add `test_bill_has_a_category()` to `tests/test_expenses.py`. Add a bill with `"category": "food"` and assert it comes back as `food`. Then add one with no category and assert it comes back as `other`.

1. Run all your tests. Your `test.db` from step 12 has no category column either, so if they pass, migration 1 just ran on `test.db` too.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests, and your own:

    ```bash
    python -m pytest tests/test_step_13_app.py tests/test_step_13_why.py tests/test_members.py tests/test_expenses.py
    ```

    Mona's check starts your app on a database exactly as step 12 left it, and on a brand-new one, and expects both to end up the same. Then, as in step 12, it puts a bug back: it saves every new bill as `"other"`, whatever category is sent, and expects your tests to fail.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Add categories with a migration"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 14.

> **Arjun:** Pulled it. My app ran migration 1 on start, and last week's trip is all there, every bill now "other" 🙌 Sending Priya a screenshot.
>
> **Priya:** My ₹30,000 villa, still there and tagged. Now the real question: who owes me what. 7 days 👀

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`no column named category` after adding the migration:** `db.migrate()` isn't called, or it's called before `db.create_tables()`. Both go right after `app = FastAPI(...)`, tables first.
- **`duplicate column name: category`:** either `category TEXT` is still in `create_tables()` *and* in the migration, so a new database gets it twice (take it out of `create_tables()`), or that `trip.db` was made while `category TEXT` was in `create_tables()` (stop the server, delete `trip.db`, and start it again).
- **The `UPDATE` crashed, and now every start says `duplicate column name`:** the `ALTER TABLE` ran and was kept, but `user_version` is still 0. Fix the `UPDATE`. Delete `test.db`. For `trip.db`, run this once in the shell:

    ```python
    >>> db = sqlite3.connect("trip.db")
    >>> db.execute("UPDATE expenses SET category = 'other'")
    >>> db.execute("PRAGMA user_version = 1")
    >>> db.commit()
    ```
- **`Incorrect number of bindings supplied`:** count the `?`s and the values in `add_expense()` and `save_expense()`. Six and six.
- **Old bills show `"category": null`:** the migration's `UPDATE` is missing, or it ran before you added it. Migration 1 has already run on that database, so editing it changes nothing there. Delete `test.db` (it's only test data), and for `trip.db`, run `UPDATE expenses SET category = 'other' WHERE category IS NULL` once in the shell.
- **The migration's commands:** `"ALTER TABLE expenses ADD COLUMN category TEXT"` and `"UPDATE expenses SET category = 'other'"`.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%2013%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
