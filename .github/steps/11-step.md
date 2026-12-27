## Step 11: Learn the SQL you need

<!-- Kind of why (for authors): Under the hood: the SQL a database understands, with ? placeholders and WHERE picking the rows -->

Since step 5, every save has wiped the trip. You've typed the Goa trip, the five friends and the villa back in more times than anyone should.

> **Priya:** 8 days ⏳
>
> **Arjun:** And sorry about all that retyping 🙈 The app keeps everything in Python dictionaries, in the server's memory. Every save restarts the server, and a restart wipes memory.
>
> **Meera:** Hang on. So once it's on a real server and *that* restarts, my ₹6,000 villa share just… vanishes?
>
> **Arjun:** Yep. Same problem, bigger stakes. It needs a **database**. You'll wire one in next step, and I'll leave you some plumbing for it. This kind of database takes its orders in SQL, so it's worth knowing a few words of it first.

A database keeps data on disk, so it's still there after a restart. In the next step, the app moves its data into one. This step is a short playground for the SQL it will use.

> [!TIP]
> **Already comfortable with `CREATE TABLE`, `INSERT`, `SELECT … WHERE`, `UPDATE` and `ALTER TABLE`, with `?` placeholders?** Skip this step. Leave `sql_basics.py` as it is, and create an empty file called `skip-sql-basics` at the top of your project folder. Then commit and push it:
>
> ```bash
> touch skip-sql-basics
> git add skip-sql-basics
> git commit -m "Skip SQL basics"
> git push
> ```
>
> (In Windows PowerShell, use `New-Item skip-sql-basics` instead of `touch`.) This step's tests now show as `skipped`, which counts as passed. Come back to this issue: Mona posts step 12, where the story carries on.


### 📖 Theory: tables, rows and SQL

A database holds **tables**, a bit like sheets in a spreadsheet: one **row** per thing, one **column** per field. You talk to it in **SQL**: each command is one sentence that says what you want, and the database answers.

You'll use **SQLite**: a whole database in one file, built into Python. There's nothing to install. Arjun made a playground for it: `scripts/sql.py` runs one SQL command on `practice.db`, a practice database holding the Goa trip sheet, and prints the answer as a table. Nothing you do there touches the app. If you break the practice data, `python -m scripts.sql --reset` puts it back.

### ⌨️ Activity: meet the practice data

1. In your project folder, with `.venv` active, run:

    ```bash
    python -m scripts.sql "SELECT * FROM bills"
    ```

    You get the whole trip sheet, one row per bill:

    ```
    id  date        description                paid_by  amount
    --  ----------  -------------------------  -------  -------
    1   2026-11-01  Cabs to the airport        Arjun    1500.0
    2   2026-11-01  Villa booking (3 nights)   Priya    30000.0
    3   2026-11-01  Dinner at the beach shack  Kabir    6000.0
    ...
    12  2026-11-04  Cabs back to the airport   Meera    2000.0
    (12 rows)
    ```

    The table is called `bills`, and its columns are `id`, `date`, `description`, `paid_by` and `amount`. Put each command in double quotes, as here, so your terminal hands it over in one piece.

### 📖 Theory: reading rows with SELECT

```sql
SELECT column1, column2 FROM table WHERE condition ORDER BY column
```

- `SELECT` names the columns you want, separated by commas. `*` means every column.
- `FROM` names the table.
- `WHERE` keeps only the rows that match. It's optional: leave it out and you get every row.
- `ORDER BY` sorts the rows. Add `DESC` for biggest first. It's optional too.

A condition compares a column with a value. Text goes in single quotes, numbers don't: `paid_by = 'Arjun'`, `amount > 5000`. The comparisons are `=`, `!=`, `<`, `>`, `<=` and `>=`, and `AND` and `OR` join two conditions. Keywords like `SELECT` can be any case, but capitals make them easy to spot.

```bash
python -m scripts.sql "SELECT description, amount FROM bills WHERE paid_by = 'Arjun'"
```

```
description              amount
-----------------------  ------
Cabs to the airport      1500.0
Scooter rental           2400.0
Groceries for the villa  2500.0
Farewell dinner          7500.0
(4 rows)
```

### ⌨️ Activity: your first queries

> **Kabir:** Go on then, show me just the bills I paid 😏
>
> **Meera:** And everything over ₹5,000, biggest first. That's where my money went.

1. Your turn: write the query for Kabir: the date, description and amount of every bill he paid. Run it.

    <details>
    <summary>Compare with yours</summary><br/>

    ```sql
    SELECT date, description, amount FROM bills WHERE paid_by = 'Kabir'
    ```

    2 rows: the beach shack dinner, twice. That's the duplicate from step 1.

    </details>

1. Your turn: write Meera's: the description and amount of every bill over ₹5,000, biggest first. Run it.

    <details>
    <summary>Compare with yours</summary><br/>

    ```sql
    SELECT description, amount FROM bills WHERE amount > 5000 ORDER BY amount DESC
    ```

    4 rows: the villa (30000.0), the farewell dinner (7500.0), then the beach shack dinner twice (6000.0).

    </details>

1. Your turn: the description and who paid, for every bill on `2026-11-03` *or* paid by Meera.

    <details>
    <summary>Compare with yours</summary><br/>

    ```sql
    SELECT description, paid_by FROM bills WHERE date = '2026-11-03' OR paid_by = 'Meera'
    ```

    5 rows: lunch in Panjim and the cabs back (Meera), plus the groceries, parasailing and farewell dinner (the 3rd).

    </details>

### 📖 Theory: adding, changing and removing rows

```sql
INSERT INTO table (column1, column2) VALUES (value1, value2)
UPDATE table SET column1 = value1, column2 = value2 WHERE condition
DELETE FROM table WHERE condition
```

- `INSERT` adds one row. List the columns, then the values in the same order. Leave out `id`: an `INTEGER PRIMARY KEY` column counts up by itself.
- `UPDATE` changes the columns after `SET`, in every row that matches the `WHERE`.
- `DELETE` removes every row that matches the `WHERE`.

For `UPDATE` and `DELETE`, the `WHERE` is optional, and that's the danger: without it, they change or remove *every* row. The playground says how many rows each command changed.

### ⌨️ Activity: change the trip

> **Kabir:** Forgot one: airport snacks, ₹450, on the 4th. On me 🍿

1. Add Kabir's bill:

    ```bash
    python -m scripts.sql "INSERT INTO bills (date, description, paid_by, amount) VALUES ('2026-11-04', 'Airport snacks', 'Kabir', 450)"
    ```

    It answers `Done. Rows changed: 1`. Check it with `SELECT * FROM bills WHERE id = 13`: the new row got id `13` by itself.

> **Kabir:** Actually it was ₹500. And can we finally bin that duplicate dinner?

1. Your turn: change bill 13's amount to `500`. Then check it.

1. Your turn: delete the duplicate dinner, bill `7`. Then list Kabir's bills again: only two this time, the dinner and the snacks.

> **Kabir:** Bet you forget the `WHERE` one day and wipe out the lot 😈

1. See what he means: `UPDATE bills SET paid_by = 'Oops'`. It changes every row in the table, and every bill is now paid by Oops. Run `python -m scripts.sql --reset` to put the trip back.

<details>
<summary>Compare with yours</summary><br/>

```sql
UPDATE bills SET amount = 500 WHERE id = 13
DELETE FROM bills WHERE id = 7
```

Each answers `Rows changed: 1`. If yours changed more, check the `WHERE`.

</details>

### 📖 Theory: making and changing tables

```sql
CREATE TABLE table (column1 TYPE, column2 TYPE)
ALTER TABLE table ADD COLUMN column TYPE
```

The types you'll need: `INTEGER` (whole numbers), `REAL` (numbers with a decimal point) and `TEXT`. Two extras go after a type:

- `PRIMARY KEY` marks the column that names each row. On an `INTEGER`, it also counts up by itself.
- `NOT NULL` means the column can't be left empty. An empty value in SQL is `NULL`, and the playground shows it as a blank.

`ALTER TABLE` changes a table that already exists, and keeps its rows. A new column starts empty in every old row.

### ⌨️ Activity: make a table, add a column

> **Priya:** The app will need a table of groups, right? Goa, the flat…

1. Your turn: make a `groups` table with an `id` that counts up by itself and a `name` that can't be empty. Then add the Goa trip to it, and `SELECT` it back.

1. Try adding a group with no name: `INSERT INTO groups (id) VALUES (5)`. It answers `SQLite says: NOT NULL constraint failed: groups.name`. The table guards itself.

> **Priya:** And one day I'll want a category on every bill. Food, travel, fun 😇

1. Add one: `ALTER TABLE bills ADD COLUMN category TEXT`. Mark the beach shack dinner as food: `UPDATE bills SET category = 'food' WHERE id = 3`. Then `SELECT id, description, category FROM bills WHERE id < 5`: only bill 3 has a category, and the others are blank.

<details>
<summary>Compare with yours</summary><br/>

```sql
CREATE TABLE groups (id INTEGER PRIMARY KEY, name TEXT NOT NULL)
INSERT INTO groups (name) VALUES ('Goa trip')
SELECT * FROM groups
```

The last one shows one row: `1  Goa trip`.

</details>

### ⌨️ Activity: SQL from Python

The app doesn't type SQL into a terminal: Python sends it. And the values come from people, like a group's name typed into `/docs`.

The **Python shell** is Python waiting at a `>>>` prompt for one line at a time, which makes it a good place to try this. Each `execute()` hands back a **cursor**, the result of the command, and the shell shows it as `<sqlite3.Cursor object at 0x…>`. Where nothing else is shown under a line below, ignore that.

1. Run `python`, and type each line after `>>>`:

    ```python
    >>> import sqlite3
    >>> db = sqlite3.connect(":memory:")
    >>> db.execute("CREATE TABLE groups (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
    >>> cursor = db.execute("INSERT INTO groups (name) VALUES (?)", ("Goa trip",))
    >>> cursor.lastrowid
    1
    >>> db.execute("SELECT id, name FROM groups WHERE id = ?", (1,)).fetchone()
    (1, 'Goa trip')
    >>> print(db.execute("SELECT id, name FROM groups WHERE id = ?", (9,)).fetchone())
    None
    ```

    - `":memory:"` is a throwaway database that lives only while the shell is open.
    - Each `?` is a **placeholder**: the value goes separately, in a **tuple**, which is like a list in round brackets that can't be changed. A tuple with one value needs a trailing comma: `("Goa trip",)`.
    - `cursor.lastrowid` is the id the database just gave the new row.
    - `.fetchone()` gives one row, or `None` when nothing matches. `.fetchall()` gives a list of rows. That `None` is how the app will know to answer `404`.

> **Priya:** The flat group's going to be "Priya's flat", by the way 🏠
>
> **Kabir:** An apostrophe in a name. Bet that breaks something 😏

1. Try it the quick way, by putting the name straight into the SQL with an f-string:

    ```python
    >>> name = "Priya's flat"
    >>> db.execute(f"INSERT INTO groups (name) VALUES ('{name}')")
    ```

    Python prints a few lines of traceback, ending in `sqlite3.OperationalError: near "s": syntax error`. The apostrophe closed the quotes around the text early. Kabir wins.

1. Now with a placeholder: `db.execute("INSERT INTO groups (name) VALUES (?)", (name,))`. It works. A placeholder keeps a value as just a value, whatever's inside it. Worse names than Priya's can trick an f-string into running SQL nobody wrote, so values always go in through `?`.

1. Type `exit()` to leave the shell.

### ⌨️ Activity: write the app's SQL

1. Open `sql_basics.py`. Your turn: replace each `None` with one SQL command, as a string, following the comment above it. They're the commands you've just used, in the form the app sends them: every value through a `?`.

1. Check them:

    ```bash
    python -m pytest tests/test_step_11_app.py tests/test_step_11_why.py
    ```

    Mona's check runs your commands, in order, on a brand-new empty database (not `practice.db`), so it starts with no tables at all.

> **Meera:** So next step my ₹6,000 survives a restart, and nobody renames everyone *Oops*? 😅
>
> **Arjun:** That's the plan. You've got the whole vocabulary now. Next, you wire it in 🔧

### ⌨️ Activity: push

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Practise the SQL the app needs"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 12.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`SQLite says: no such column: Arjun`:** text values need single quotes: `'Arjun'`.
- **Your terminal complains about quotes:** put the whole command in double quotes, and use single quotes inside it.
- **`SQLite says: table groups already exists`:** you ran the `CREATE TABLE` twice. Carry on, or `--reset` and start again.
- **The practice data looks wrong:** `python -m scripts.sql --reset`.
- **`Incorrect number of bindings supplied`:** count the `?`s and the values in the tuple. They must match, in the same order.
- **`RENAME_GROUP` renamed both groups:** it's missing `WHERE id = ?`.
- **`GROUP_BY_ID` always finds group 1:** you typed the id into the SQL. Use `WHERE id = ?`.
- **`ADD_GROUP` adds the same name every time:** the name is typed into the SQL. Use `VALUES (?)`.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%2011%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
