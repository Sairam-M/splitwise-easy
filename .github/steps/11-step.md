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

A database holds **tables**, a bit like sheets in a spreadsheet: one **row** per thing, one **column** per field. You talk to it in **SQL**, where each command is one sentence that says what you want, like `SELECT name FROM groups WHERE id = 1`. You'll use **SQLite**: a whole database in one file, built into Python as `sqlite3`. There's nothing to install.

### ⌨️ Activity: make a table in the Python shell

The **Python shell** is Python waiting at a `>>>` prompt for one line at a time. It runs each line and shows the answer straight away, which makes it a good playground.

1. Open a terminal in your project folder, activate `.venv`, and run `python`. Type each line after `>>>` and press Enter. Each `execute()` hands back a **cursor**, the result of the command, and the shell shows it as `<sqlite3.Cursor object at 0x…>`. Where nothing else is shown under a line, ignore that.

    ```python
    >>> import sqlite3
    >>> db = sqlite3.connect(":memory:")
    >>> db.execute("CREATE TABLE groups (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
    ```

    `":memory:"` makes a practice database that lives only while the shell is open, so nothing you try here can touch the real trip. The table has two columns. `INTEGER PRIMARY KEY` is a whole number that counts up by itself, and `TEXT NOT NULL` is text that can't be left empty.

### ⌨️ Activity: add and read rows

1. Add two groups:

    ```python
    >>> db.execute("INSERT INTO groups (name) VALUES (?)", ("Goa trip",))
    >>> cursor = db.execute("INSERT INTO groups (name) VALUES (?)", ("Flat",))
    >>> cursor.lastrowid
    2
    ```

    The `?` is a **placeholder**. The value goes separately, in a **tuple**: like a list, but in round brackets, and it can't be changed. A tuple with one value needs a trailing comma: `("Flat",)`. You never gave an id: the database counted up, and `cursor.lastrowid` tells you the id it just used.

1. Read them back. `SELECT` lists the columns you want, and `WHERE` picks the rows:

    ```python
    >>> db.execute("SELECT id, name FROM groups").fetchall()
    [(1, 'Goa trip'), (2, 'Flat')]
    >>> db.execute("SELECT id, name FROM groups WHERE id = ?", (2,)).fetchone()
    (2, 'Flat')
    >>> print(db.execute("SELECT id, name FROM groups WHERE id = ?", (9,)).fetchone())
    None
    ```

    `.fetchall()` gives a list of rows, and `.fetchone()` gives one row, or `None` when nothing matches. That `None` is how the app will know to answer `404`.

> **Priya:** The flat group's going to be called "Priya's flat", by the way 🏠
>
> **Kabir:** An apostrophe in a name. Bet that breaks something 😏

1. Try it the quick way, by putting the name straight into the SQL text with an f-string:

    ```python
    >>> name = "Priya's flat"
    >>> db.execute(f"INSERT INTO groups (name) VALUES ('{name}')")
    ```

    Python prints a few lines of traceback, ending in `sqlite3.OperationalError: near "s": syntax error`. The apostrophe ended the SQL text early. Kabir wins.

1. Now with a placeholder:

    ```python
    >>> db.execute("INSERT INTO groups (name) VALUES (?)", (name,))
    >>> db.execute("SELECT name FROM groups WHERE id = 3").fetchone()
    ("Priya's flat",)
    ```

    A placeholder keeps a value as just a value, whatever's inside it. Worse names than Priya's can trick an f-string into running SQL nobody wrote, so values always go in through `?`.

### ⌨️ Activity: change rows and tables

1. Rename the Goa trip. `UPDATE` sets new values, and `WHERE` says which row:

    ```python
    >>> db.execute("UPDATE groups SET name = ? WHERE id = ?", ("Goa 2026", 1))
    >>> db.execute("SELECT id, name FROM groups").fetchall()
    [(1, 'Goa 2026'), (2, 'Flat'), (3, "Priya's flat")]
    ```

> **Kabir:** Bet you forget the `WHERE` one day and rename every group 😈

1. See what he means: `db.execute("UPDATE groups SET name = ?", ("Oops",))`, then read all the groups again. Every row is now called `Oops`. Without `WHERE`, an `UPDATE` changes every row.

> **Priya:** Can a group have a note? The flat's wifi password has to live somewhere 📶

1. That's a new column. `ALTER TABLE` changes the table itself, and keeps its rows:

    ```python
    >>> db.execute("ALTER TABLE groups ADD COLUMN note TEXT")
    >>> db.execute("SELECT * FROM groups").fetchall()
    [(1, 'Oops', None), (2, 'Oops', None), (3, 'Oops', None)]
    ```

    `SELECT *` means every column. The old rows got the new column, empty (`None`) until someone fills it in.

Those are the five commands the app needs:

| SQL | Does |
| --- | --- |
| `CREATE TABLE` | makes a table, and names its columns |
| `INSERT` | adds a row |
| `SELECT` | reads rows, with `WHERE` to pick which |
| `UPDATE` | changes rows, with `WHERE` to pick which |
| `ALTER TABLE` | changes a table, for example adds a column |

1. Type `exit()` to leave the shell.

### ⌨️ Activity: write the app's SQL

1. Open `sql_basics.py`. Your turn: replace each `None` with one SQL command, as a string, following the comment above it. They're the commands you just tried, in the form the app will use: every value through a `?`.

1. Check them:

    ```bash
    python -m pytest tests/test_step_11_app.py tests/test_step_11_why.py
    ```

    Mona's check runs your commands, in order, on a fresh practice database.

> **Meera:** So next step my ₹6,000 survives a restart, and nobody renames the trip *Oops*? 😅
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

- **`sqlite3.OperationalError: table groups already exists`:** you ran the `CREATE TABLE` twice. Carry on, or `exit()` and start the shell again for a fresh practice database.
- **`Incorrect number of bindings supplied`:** count the `?`s and the values in the tuple. They must match, in the same order.
- **`RENAME_GROUP` renamed both groups:** it's missing `WHERE id = ?`.
- **`GROUP_BY_ID` always finds group 1:** you typed the id into the SQL. Use `WHERE id = ?`.
- **`ADD_GROUP` adds the same name every time:** the name is typed into the SQL. Use `VALUES (?)`.
- **The columns come out wrong:** `CREATE_GROUPS` needs exactly `id INTEGER PRIMARY KEY` and `name TEXT NOT NULL`.

</details>
