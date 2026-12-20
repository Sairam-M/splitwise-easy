## Step 14: Settle up and explain it back

<!-- Kind of why (for authors): Explain it back -->

The app keeps every bill now, safely. It still can't do the one sum the whole trip is waiting for.

> **Meera:** 6 days to Priya's rent ⏳ I said I'd pay once the app shows me what I owe. Still waiting 😤
>
> **Arjun:** And I'm still owed my ₹1,300. Remember my sheet? You checked it by hand, back on day one.
>
> **Rohan:** Just tell me who pays whom. Then I can stop thinking about it.

This step, the app does that sum for everyone, then says who pays whom.

### ⌨️ Activity: load Arjun's sheet

> **Arjun:** So nobody retypes the whole trip, I wrote a loader. It puts my sheet into the app as a new group, and skips the dinner I typed twice: the row you found, from your `trip_facts.py`.

1. Open `scripts/load_trip.py` and read it. It runs `create_tables()` and `migrate()`, then adds a group, its five members and the sheet's bills, using the `db` functions you know, `add_member()` included.

1. Stop the server if it's running. From your project folder, run:

    ```bash
    python -m scripts.load_trip
    ```

    It prints `Loaded 11 bills into group 3, Goa trip (from the sheet)`, with your group's id in place of `3`. Note it down: it's the id you'll use for the rest of this step.

1. Start the server, and list that group's bills with `GET /groups/{group_id}/expenses`: 11 bills, every one marked `"other"`.

### 📖 Theory: what a balance is

A person's **balance** is what they paid, minus their share of every bill they were part of. Positive means the others owe them. Negative means they owe.

Take Arjun's cabs to the airport: ₹1,500, shared by all five, so ₹300 each. Arjun paid ₹1,500 and his share is ₹300, so that bill puts him at +₹1,200. Each of the other four is at −₹300. The payer is in `shared_by` too, so he pays his own share like everyone else.

Add those up: +1,200 − 300 − 300 − 300 − 300 = 0. That's true of every bill, because the payer gets the whole amount, and the shares taken off add up to that same amount. So **all the balances in a group add up to zero**: every rupee someone is owed is a rupee someone else owes. It's a quick check that the sums are right.

One catch: ₹1,000 shared by three is ₹333.333… each, and money only has 2 places. So each balance is rounded to 2 places at the end: the payer is at +666.67, and the other two at −333.33. Those add up to +0.01, a paisa that nobody can split. Within a paisa per person counts as zero.

### ⌨️ Activity: work out the balances

1. In `app/splitting.py`, add this below `share()`:

    ```python
    def balances(members, expenses):
        """What each member is owed (positive) or owes (negative), rounded to 2 places."""
        totals = {name: 0 for name in members}
        for bill in expenses:
            pass  # Your turn
        return {name: round(amount, 2) for name, amount in totals.items()}
    ```

    `{name: 0 for name in members}` builds a dictionary with every member at `0`, like `{"Arjun": 0, "Priya": 0, …}`. The last line builds one the same way: `.items()` hands you each name with its total, and `round(amount, 2)` keeps 2 places.

1. Your turn: replace `pass` with the two parts of a bill. Add the bill's `amount` to the total of whoever `paid_by` names. Then, for each name in `shared_by`, take off that person's share: `share(bill["amount"], len(bill["shared_by"]))`. That's Arjun's `share()`, already in the same file.

1. Your turn: in `app/main.py`, import `balances` next to `share`, and add `GET /groups/{group_id}/balances`. Call the function `group_balances`, so it doesn't hide the `balances()` you imported. It gets the group with `get_group(group_id)` (so a missing group is a `404`), and returns `balances(group["members"], db.group_expenses(group_id))`.

> **Kabir:** Bet they don't add up to zero. Somebody's rupees always go missing 😏

1. Restart the server, and call `GET /groups/{group_id}/balances` with your sheet group's id:

    ```json
    {"Arjun": 1300.0, "Priya": 20600.0, "Kabir": -5600.0, "Meera": -7500.0, "Rohan": -8800.0}
    ```

    Arjun's ₹1,300, the same as you worked out by hand in step 1. And 1,300 + 20,600 − 5,600 − 7,500 − 8,800 = 0. Kabir loses this one.

You send the five balances to the group.

> **Meera:** ₹7,500. Fair enough. But who do I send it to? Priya? Arjun? Half each? 🤔
>
> **Rohan:** And I'm at −₹8,800, so I'm not square yet. Tell me how we get there: who pays whom, in as few payments as possible.

### 📖 Theory: who pays whom

Three people owe, and two are owed. If each person who owes paid a bit to each person owed, that would be six payments. A simple rule needs fewer:

1. Take the person who owes the most, and the person who is owed the most.
1. The first pays the second the *smaller* of the two amounts. That brings one of them to zero.
1. Repeat until everyone is within a paisa of zero.

Each round brings at least one person to zero, so five people never need more than four payments. For Goa: Rohan owes the most (₹8,800), and Priya is owed the most (₹20,600). Rohan pays her ₹8,800, which squares Rohan, and Priya is still owed ₹11,800. Then Meera owes the most… and so on.

A rule like this, which always takes the biggest step it can right now, is called **greedy**. It doesn't always find the fewest payments possible, but it's simple, and it's where most apps start.

### ⌨️ Activity: settle up

1. In `app/splitting.py`, add this below `balances()`:

    ```python
    def settle_up(owed):
        """Who pays whom, so everyone ends at zero: the biggest debt pays the biggest credit, again and again."""
        left = dict(owed)
        payments = []
        while left:
            debtor = min(left, key=left.get)
            creditor = max(left, key=left.get)
            amount = None  # Your turn
            if amount < 0.01:
                break
            payments.append({"from": debtor, "to": creditor, "amount": amount})
            left[debtor] += amount
            left[creditor] -= amount
        return payments
    ```

    - `owed` is the dictionary of balances. `dict(owed)` makes a copy to work on, so the one you were given stays as it was.
    - `min(left, key=left.get)` gives the *name* whose balance is smallest, which is whoever owes the most (the most negative). `key=left.get`, with no brackets, tells `min` to compare the names by their balances. `max` gives whoever is owed the most.
    - `while left:` runs as long as there's anyone in the group, so an empty group simply has no payments.
    - Once the biggest payment left is under a paisa, everyone is square, and it stops.

1. Your turn: replace `None` with the smaller of what the debtor owes and what the creditor is owed, rounded to 2 places. What someone owes is negative, so what the debtor owes is `-left[debtor]`. `min(a, b)` gives the smaller of two numbers.

1. In `main.py`, import `settle_up` too, and add `GET /groups/{group_id}/settle-up`, with a function called `group_settle_up` that returns `settle_up(group_balances(group_id))`. Using `group_balances()` means a missing group is a `404` here too.

1. In `PLAN.md`, add a row to the table for Rohan's sharper wish: **Who pays whom**, `GET`, `/groups/{group_id}/settle-up`. Under **Things**, add **Payment**: who pays whom, and how much. Worked out from balances.

1. Restart the server, and call `GET /groups/{group_id}/settle-up`:

    ```json
    [
      {"from": "Rohan", "to": "Priya", "amount": 8800.0},
      {"from": "Meera", "to": "Priya", "amount": 7500.0},
      {"from": "Kabir", "to": "Priya", "amount": 4300.0},
      {"from": "Kabir", "to": "Arjun", "amount": 1300.0}
    ]
    ```

    Four payments. You send them to the group.

> **Meera:** Before anyone pays: is this tested? Last time Kabir found a bug in about five minutes 🙈

### ⌨️ Activity: test it

1. Your turn: add `test_balances_add_to_zero()` to `tests/test_expenses.py`. Make a group of three, add a bill of your own that doesn't split evenly between them (not the ₹1,000 from above), and get the group's balances. Work out the payer's balance by hand, rounded to 2 places, and assert it. Then assert the balances add up to zero, give or take a paisa per person:

    ```python
    assert abs(sum(balances.values())) <= 0.01 * len(balances)
    ```

    `balances.values()` is just the amounts, `sum()` adds them up, and `abs()` drops the minus sign, so a paisa over or under both count.

1. Run all your tests.

### ⌨️ Activity: explain it back

> **Meera:** And before I send ₹7,500, I want to hear it from you, not the app. The others have questions too 😄

1. Open `EXPLAIN.md`. It has five questions, one from each friend. Answer each in your own words, in a few sentences, as you'd say it to them. You don't need code. Mona checks that each one has a real answer, not whether it's worded a certain way: this part is for you.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests, and your own:

    ```bash
    python -m pytest tests/test_step_14_app.py tests/test_step_14_why.py tests/test_members.py tests/test_expenses.py
    ```

    Mona's check loads Arjun's sheet into a fresh database and expects the balances and the four payments above. Then it forgets to take the payer's own share off, and expects your tests to fail.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Add balances and settle up"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts the course review.

> **Rohan:** ₹8,800 to Priya, sent. All square. I can stop thinking about it now 😌
>
> **Meera:** Read your answers. "Worked out every time, so fixing Kabir's dinner fixed everyone's." Okay, I get it now. ₹7,500, sent ✅
>
> **Kabir:** ₹4,300 to Priya and ₹1,300 to Arjun. Two payments, but at least they add up 😏
>
> **Arjun:** ₹1,300, exactly. It took a database, a migration and you, but we got there 🙌
>
> **Priya:** ₹20,600 in. Rent paid, 6 days early 🏠 Next trip, the app comes first.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`Loaded 12 bills`:** `DUPLICATE_ID` in `trip_facts.py` isn't the dinner's later copy, so it was loaded twice. Fix it (step 1 has it), and run the loader again. Each run adds a new group, so use the newest id.
- **`ModuleNotFoundError` from the loader:** run it from your project folder, as `python -m scripts.load_trip`, with `.venv` active.
- **`RecursionError: maximum recursion depth exceeded`:** your endpoint function is called `balances`, so it calls itself instead of the one in `splitting.py`. Rename it `group_balances`.
- **The balances add up to more than zero:** a share is missing. Take one off *everyone* in `shared_by`, the payer included.
- **`TypeError: get expected at least 1 argument, got 0`:** you wrote `key=left.get()`. Leave the brackets off: `min` calls it for each name itself.
- **`TypeError: '<' not supported between instances of 'NoneType' and 'int'`:** `amount` is still `None`.
- **Settle-up gives `[]` for the Goa trip:** what someone owes is negative. Use `-left[debtor]`, not `left[debtor]`.
- **The two lines inside the loop in `balances()`:** `totals[bill["paid_by"]] += bill["amount"]`, then `for name in bill["shared_by"]:` with `totals[name] -= share(bill["amount"], len(bill["shared_by"]))` inside it.
- **The amount in `settle_up()`:** `amount = round(min(-left[debtor], left[creditor]), 2)`.

</details>
