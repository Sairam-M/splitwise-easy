## Step 14: Work out what everyone owes

<!-- Kind of why (for authors): Explain it back -->

The app keeps every bill now, safely. It still can't do the one sum the whole trip is waiting for.

> **Meera:** 6 days to Priya's rent ⏳ I said I'd pay once the app shows me what I owe. Still waiting 😤
>
> **Arjun:** And I'm still owed my ₹1,300. Remember my sheet? You checked it by hand, back on day one.
>
> **Rohan:** And I'd like to know when we're all square, so I can stop thinking about it.

This step, the app does that sum for everyone.

### ⌨️ Activity: load Arjun's sheet

> **Arjun:** So nobody retypes the whole trip, I wrote a loader. It puts my sheet into the app as a new group, and skips the dinner I typed twice: the row you found, from your `trip_facts.py`.

1. Open `scripts/load_trip.py` and read it. It runs `create_tables()` and `migrate()`, then adds a group, its five members and the sheet's bills, using the `db` functions you know, `add_member()` included.

1. Stop the server if it's running. From your project folder, run:

    ```bash
    python -m scripts.load_trip
    ```

    It prints `Loaded 11 bills into group 2, Goa trip (from the sheet)`, with your new group's id in place of `2`. Note it down: it's the id you'll use for the rest of this step.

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

> **Meera:** ₹7,500. Fair enough. But before anyone pays: is this tested? Last time Kabir found a bug in about five minutes 🙈

### ⌨️ Activity: test it

1. Your turn: add `test_balances_add_to_zero()` to `tests/test_expenses.py`. Make a group of three, add a bill of your own that doesn't split evenly between them (not the ₹1,000 from above), and get the group's balances. Work out the payer's balance by hand, rounded to 2 places, and assert it with `==`. That's safe here, because the app rounds to exactly that number. Then assert the balances add up to zero, give or take a paisa per person:

    ```python
    assert abs(sum(balances.values())) <= 0.01 * len(balances)
    ```

    `balances.values()` is just the amounts, `sum()` adds them up, and `abs()` drops the minus sign, so a paisa over or under both count.

1. Run all your tests.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests, and your own:

    ```bash
    python -m pytest tests/test_step_14_app.py tests/test_step_14_why.py tests/test_members.py tests/test_expenses.py
    ```

    Mona's check loads Arjun's sheet into a fresh database and expects the balances above. Then it forgets to take the payer's own share off, and expects your tests to fail.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Add balances"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 15.

> **Arjun:** Pulled it. Tests are green on my laptop too ✅
>
> **Meera:** Then ₹7,500 it is. But who do I send it to? Priya? Arjun? Half each? 🤔
>
> **Rohan:** And I'm at −₹8,800, so I'm not square yet. Tell me how we get there: who pays whom, in as few payments as possible.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`Loaded 12 bills`:** `DUPLICATE_ID` in `trip_facts.py` isn't the dinner's later copy, so it was loaded twice. Fix it (step 1 has it), and run the loader again. Each run adds a new group, so use the newest id.
- **`ModuleNotFoundError` from the loader:** run it from your project folder, as `python -m scripts.load_trip`, with `.venv` active.
- **`RecursionError: maximum recursion depth exceeded`:** your endpoint function is called `balances`, so it calls itself instead of the one in `splitting.py`. Rename it `group_balances`.
- **The balances add up to more than zero:** a share is missing. Take one off *everyone* in `shared_by`, the payer included.
- **The two lines inside the loop in `balances()`:** `totals[bill["paid_by"]] += bill["amount"]`, then `for name in bill["shared_by"]:` with `totals[name] -= share(bill["amount"], len(bill["shared_by"]))` inside it.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%2014%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
