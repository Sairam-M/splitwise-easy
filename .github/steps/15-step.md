## Step 15: Settle up and explain it back

<!-- Kind of why (for authors): Explain it back -->

Everyone knows their balance now. Nobody has paid a rupee.

> **Meera:** 5 days to Priya's rent ⏳ I know it's ₹7,500. I still don't know who it goes to 🤷‍♀️
>
> **Rohan:** Same. Who pays whom, and as few payments as we can get away with.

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

1. In `PLAN.md`, add a row to the table for Rohan's sharper wish: **Who pays whom**, Rohan, `GET`, `/groups/{group_id}/settle-up`. Under **Things**, add **Payment**: who pays whom, and how much. Worked out from balances.

1. Restart the server, and call `GET /groups/{group_id}/settle-up`, with the id of the group Arjun's loader made in step 14:

    ```json
    [
      {"from": "Rohan", "to": "Priya", "amount": 8800.0},
      {"from": "Meera", "to": "Priya", "amount": 7500.0},
      {"from": "Kabir", "to": "Priya", "amount": 4300.0},
      {"from": "Kabir", "to": "Arjun", "amount": 1300.0}
    ]
    ```

    Four payments. You send them to the group.

> **Meera:** And before I send ₹7,500, I want to hear it from you, not the app. The others have questions too 😄

### ⌨️ Activity: explain it back

1. Open `EXPLAIN.md`. It has five questions, one from each friend. Answer each in your own words, in a few sentences, as you'd say it to them. You don't need code. Mona checks that each one has a real answer, not whether it's worded a certain way: this part is for you.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests, and your own:

    ```bash
    python -m pytest tests/test_step_15_app.py tests/test_step_15_why.py tests/test_members.py tests/test_expenses.py
    ```

    Mona's check loads Arjun's sheet into a fresh database and expects the four payments above, checks that payments always bring a group to zero, and reads that every question in `EXPLAIN.md` has an answer.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Add settle up"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts the course review.

> **Rohan:** ₹8,800 to Priya, sent. All square. I can stop thinking about it now 😌
>
> **Meera:** Read your answers. Okay, I get it now: nothing is saved that can go stale, so one fixed bill fixes everyone. ₹7,500, sent ✅
>
> **Kabir:** ₹4,300 to Priya and ₹1,300 to Arjun. Two payments, but at least they add up 😏
>
> **Arjun:** ₹1,300, exactly. It took a database, a migration and you, but we got there 🙌
>
> **Priya:** ₹20,600 in. Rent paid, 5 days early 🏠 Next trip, the app comes first.
>
> **Kabir:** Hold on. Not long ago this was a spreadsheet with my dinner in it twice. Now it's a real backend: endpoints, checks, tests that catch me, a database that survives restarts, and it does the maths 🎉
>
> **Rohan:** And it settled five friends without one argument. That's the real miracle 🥳
>
> **Meera:** One small thing… it's still not on my phone 📱 I'm still asking you to run it for me.
>
> **Arjun:** Next up: a proper web app on top of this API, so Meera can open it herself. Coming soon 👀 For now: party at mine, I'm paying. Someone add it to the app 🍕

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`TypeError: get expected at least 1 argument, got 0`:** you wrote `key=left.get()`. Leave the brackets off: `min` calls it for each name itself.
- **`TypeError: '<' not supported between instances of 'NoneType' and 'int'`:** `amount` is still `None`.
- **Settle-up gives `[]` for the Goa trip:** what someone owes is negative. Use `-left[debtor]`, not `left[debtor]`.
- **The amount in `settle_up()`:** `amount = round(min(-left[debtor], left[creditor]), 2)`.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%2015%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
