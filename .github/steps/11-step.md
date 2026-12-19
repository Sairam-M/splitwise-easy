## Step 11: Split money without losing paise

<!-- Kind of why (for authors): Under the hood: why 0.1 + 0.2 is not 0.3, and why apps count money in whole paise -->

Bills can be added, listed and fixed now. Kabir, as promised, isn't done.

> **Priya:** 8 days ⏳
>
> **Kabir:** 🐞 **Bug report #7**
> **Try:** the scooter place just took ₹1,000 off *my* card for that scratch 🙄 Arjun, Rohan and I rode, so split it three ways with `/split`.
> **Expected:** three amounts we can actually pay, adding up to exactly ₹1,000.
> **I bet you get:** a number nobody can pay.

### ⌨️ Activity: split the scratch

1. Start the server and open http://127.0.0.1:8000/split?amount=1000&people=3. It answers `{"share":333.3333333333333}`. Kabir wins his bet: nobody can pay a third of a paisa.

> **Priya:** Then just round it to paise?
>
> **Kabir:** Round it and the scooter guy chases us for a paisa forever. Watch 😏

You'll try rounding in the **Python shell**: Python waiting at a `>>>` prompt for one line at a time, which it runs and answers straight away. It's handy for trying an idea before it goes into a file.

1. Open a second terminal in your project folder, activate `.venv`, and run `python`. At the `>>>` prompt, type each line below and press Enter. Python's answer appears under it.

    ```python
    >>> round(1000 / 3, 2)
    333.33
    >>> 333.33 * 3
    999.99
    ```

Three rounded shares come to ₹999.99. One paisa short, as Kabir said.

1. Your turn first: three shares that add up to exactly ₹1,000, each in whole paise (like ₹333.33, never ₹333.333). What are they, and who pays the odd paisa? Jot your answer down.

> **Arjun:** Easy. Two of us pay 333.33, and the third pays whatever's left.
>
> **Kabir:** Bet that comes out weird too 👻

1. Try Arjun's way in the shell:

    ```python
    >>> 1000 - 333.33 - 333.33
    333.3400000000001
    ```

Not 333.34, but 333.3400000000001. Arjun's idea was right. The maths underneath it wasn't.

### 📖 Theory: why 0.1 + 0.2 isn't 0.3

Try one more line in the shell:

```python
>>> 0.1 + 0.2
0.30000000000000004
```

A `float` stores a number in binary, as a sum of halves, quarters, eighths and so on. Some numbers fit exactly: 0.5 is one half, 0.25 is one quarter. Most decimals don't. 0.1 in binary goes on forever, the way ⅓ is 0.3333… in decimal. Python keeps the closest value that fits, which is a tiny bit off. Each sum adds a little more error, and it shows up when you print the result or compare it with `==`: `0.1 + 0.2 == 0.3` is `False`.

That's fine for a scooter's speed. It isn't fine for money. A balance that should be exactly 0 comes out as 0.0000000000001, and the group is never "all square".

So apps that handle money count it in the smallest unit, as whole numbers: paise, not rupees. ₹1,000 is `100000` paise. Whole numbers (`int`) are always exact in Python. People still type and read rupees, so the app takes rupees in and gives rupees back. Paise are only for the maths in between: turn rupees into paise first, and back into rupees at the very end.

One catch when turning rupees into paise. Try it:

```python
>>> 19.99 * 100
1998.9999999999998
>>> int(19.99 * 100)
1998
>>> round(19.99 * 100)
1999
```

`int()` just chops off everything after the point, so a paisa vanishes. `round()` goes to the nearest whole number. Use `round()`.

To split whole paise, two operators do the work. `//` divides and drops what's left over, and `%` gives what's left over:

```python
>>> 100000 // 3
33333
>>> 100000 % 3
1
```

Everyone pays 33333 paise, and 1 paisa is spare. Give it to the first person: `[33334, 33333, 33333]`. That adds up to exactly `100000`. Compare with the shares you jotted down. With ₹100 between 7, `10000 // 7` is 1428 with 4 spare, so the first four pay 1429. Each spare paisa goes to a different person, so no share is ever more than a paisa off another.

Type `exit()` to leave the shell.

### ⌨️ Activity: split in whole paise

Arjun's `share()` in `app/splitting.py` still answers one share in rupees. Leave it as it is: `/split` and his script use it. The new function goes next to it.

1. Your turn: in `app/splitting.py`, below `share()`, write `split_paise(total_paise, people)`. It returns a list with one share per person, in paise:
    - `base` is `total_paise // people`, and `extra` is `total_paise % people`.
    - Loop over the people with `for i in range(people):`. The first `extra` of them (while `i < extra`) get `base + 1`, and the rest get `base`.

1. Check it in a new shell. The shell loads a file only once, so after each change, `exit()` and run `python` again.

    ```python
    >>> from app.splitting import split_paise
    >>> split_paise(100000, 3)
    [33334, 33333, 33333]
    ```

### ⌨️ Activity: tests that catch a lost paisa

`split_paise()` is a plain function, so its tests don't need a `client`: call it and assert on what it returns.

1. Create `tests/test_splitting.py` with this first test:

    ```python
    from app.splitting import split_paise


    def test_scratch_adds_up():
        assert sum(split_paise(100000, 3)) == 100000
    ```

> **Kabir:** Next trip, the cousins come and we're seven. Bet ₹100 between 7 loses paise 😏

Bugs in splitting hide in particular numbers. A split with nothing spare (₹30,000 for the villa between 5) can't show who gets the spare paise. A split with one spare paisa can't show that they're shared out. Pick test numbers that cover each case.

1. Your turn: add two tests.
    - `test_villa_splits_evenly()`: ₹30,000 between 5, so `split_paise(3000000, 5)`, gives five shares of `600000`.
    - `test_shares_are_fair()`: ₹100 between 7, so `split_paise(10000, 7)`. The shares add up to `10000`, and the biggest is at most 1 paisa more than the smallest. `max()` and `min()` give you those.

1. Run `python -m pytest tests/test_splitting.py`. All three pass.

Mona's check hands your tests two broken versions of `split_paise()`, and expects your tests to fail on each.

### ⌨️ Activity: show each person's share of a bill

> **Kabir:** Right, but I don't want to do paise maths in my head. Show me my bit of any bill.

1. Your turn first: add Kabir's wish, "my bit of a bill", to the **What we need** table in `PLAN.md`. Which thing is it about? Is it adding or looking? Does it send data?

1. Check your row: `GET` to `/groups/{group_id}/expenses/{expense_id}/shares`, with no body. Shares are worked out from the bill, like balances, so nothing new is stored. Change yours to match.

1. Your turn: in `app/main.py`, import `split_paise` next to `share`, and add the endpoint, with a function called `expense_shares()`.
    - Find the bill with `find_expense()`, and keep its names as `people = record["shared_by"]`.
    - Turn its amount into paise with `round(record["amount"] * 100)`, and split that with `split_paise(..., len(people))`.
    - Return a dictionary of each name and their share in rupees: start with `result = {}`, loop over `range(len(people))`, and set `result[people[i]] = shares[i] / 100`.

1. Save, and set the trip up again: the group, the five friends, and Kabir's scratch, paid by Kabir and shared by Arjun, Kabir and Rohan:

    ```json
    {"description": "Scooter scratch", "amount": 1000, "paid_by": "Kabir", "shared_by": ["Arjun", "Kabir", "Rohan"]}
    ```

> **Arjun:** So whoever's first in `shared_by` pays the spare paisa? That's me. Fine, one for the team 🫡

1. Open http://127.0.0.1:8000/groups/1/expenses/1/shares. You get `{"Arjun":333.34,"Kabir":333.33,"Rohan":333.33}`: three amounts anyone can pay, adding up to exactly ₹1,000. That's what Kabir's bug report expected.

> **Kabir:** `/split` can stay haunted for Arjun's script. I'm using `/shares` for every bill now. #7 closed, *if* it adds up 😤
>
> **Priya:** 8 days, every bill exact to the paisa, and still no balance 😬
>
> **Meera:** So when do I see what I owe? 👀

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests, and your own:

    ```bash
    python -m pytest tests/test_step_11_app.py tests/test_step_11_why.py tests/test_splitting.py
    ```

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Split bills in whole paise"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 12.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`python` at the `>>>` prompt gives `NameError`:** you're already in the shell. Type the Python line on its own, without `python` in front.
- **`ModuleNotFoundError: No module named 'app'` in the shell:** start `python` from your project folder, the one with `app/` in it.
- **The shell still shows your old `split_paise()`:** `exit()` and run `python` again. It loaded the file before your change.
- **`split_paise()`:** `base = total_paise // people`, `extra = total_paise % people`, `shares = []`, then the loop with `shares.append(base + 1)` or `shares.append(base)`, then `return shares`.
- **Shares come back like `33333.333333333336`:** you used `/` where you need `//`.
- **`/shares` gives `404` for bill 1:** saving restarted the app. Set up the trip, the five and the scratch again.
- **`expense_shares()`:** `record = find_expense(group_id, expense_id)`, `people = record["shared_by"]`, `shares = split_paise(round(record["amount"] * 100), len(people))`, then the loop that fills `result`, then `return result`.
- **Arjun's share is `333.33`, not `333.34`:** the spare paisa should go to the *first* people in `shared_by`. Check `i < extra`.

</details>
