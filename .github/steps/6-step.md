## Step 6: Plan the app together

<!-- Kind of why (for authors): Trade-offs: design before you build. A path identifies a record and a query string filters; balances are calculated, not stored -->

The app can make groups now. Back in the group chat:

> **Priya:** Okay, real deadline: my rent is due on the 1st, and ₹30,000 of it went on the villa 😬 Can we please settle Goa before then?
>
> **Arjun:** We can! But I keep adding bits as people ask, and I've lost track of what's left. Chai and laptops on Saturday? Let's plan the whole app properly, then build.
>
> **Meera:** A planning meeting I can actually help with? I'm in ☕

It's Saturday, and everyone's on a call. Arjun has pushed a `PLAN.md` to the repo with what people said in the chat. Pull it up on your copy: you're taking the notes.

> **Arjun:** Right, chai's here. Let's start planning ☕ Three questions, in order. What do we need? What are the *things* the app has to remember? And what can we do with them? Then we put the plan into the code.

### ⌨️ Activity: what do we need?

> **Arjun:** Question one, and forget code for a minute. What should the app let you *do*?
>
> **Meera:** Open it and see what I owe. That's it. That's all I want 😅
>
> **Kabir:** Add a bill the second I pay, so I don't forget it. Or add it twice 🙈 Oh, and show me just the bills *I* paid. I swear I'm not the problem.
>
> **Priya:** Keep the flat's bills separate from Goa.
>
> **Rohan:** Know when we're all square, so I can stop thinking about it.

1. Open `PLAN.md`. The friends' wishes are under **What we need**. Add one of your own: something you'd want from a bill-splitting app.

> **Arjun:** Keep them coming. If one isn't needed to settle Goa by the 1st, we'll park it under **Open questions** and come back to it.

### ⌨️ Activity: what are the things?

> **Arjun:** Question two. Every wish is about some *thing*: a bill, a group, a person. The app has to remember those things, and everything it does is adding one, showing one, or working something out from them. So if we get the things right, the rest follows.
>
> **Meera:** Like the Goa trip itself? We already made that.
>
> **Arjun:** Exactly. The Goa trip is a **group**, and the app keeps its id and its name. Priya's flat would be another group.

1. Your turn first: under **Things** in `PLAN.md`, list the other things you can spot in the wishes. Look for the nouns. For each one, write a few words on what it holds, the way a group has an id and a name.

1. Then mark each one: does the app **store** it, or can it **work it out** from the others?

<details>
<summary>Compare with the group's list</summary><br/>

- **Group:** an id, a name, and its members. *(Goa trip, Flat 4B)*
- **Member:** a person's name, inside a group.
- **Expense:** what it was for, the amount, who paid, and who shares it. *(the villa: ₹30,000, paid by Priya, shared by all five)*
- **Balance:** what each person is owed, or owes.

</details>

How did you mark Balance? The friends didn't agree either:

> **Kabir:** Easy. We keep a balance for each person and update it every time someone adds a bill.
>
> **Priya:** And when someone fixes a bill? Like when *somebody* types ₹60,000 for dinner instead of ₹6,000? Then every balance it touched is wrong, and we have to remember to fix them all.
>
> **Kabir:** …that was hypothetical, right? 😶
>
> **Arjun:** 😂 Priya's right. Balances come *from* the expenses. If we work them out fresh every time someone asks, they can never be out of date. So we store groups, members and expenses, and we **calculate** balances.

That's **data modelling**: deciding which things to store, what each one holds, and what you can work out from the rest instead of storing it twice. Your list of things becomes the app's shapes, like `NewGroup`, and later its database tables.

### ⌨️ Activity: what can we do with them?

> **Arjun:** Question three. Each wish becomes a request: a method, a path, a body if it sends data, and the code it answers with. That list is our **contract**, the promise of what the server accepts. Two rows nobody said out loud, though: a group needs people in it, and you need to see who's in it.

The first row is already done, from step 5:

| What | Method | Path | Body | Answers |
| --- | --- | --- | --- | --- |
| Make a group | `POST` | `/groups` | `{"name": "Goa trip"}` | `201` |

1. Your turn first: under **Contract** in `PLAN.md`, write a row for each wish, plus Arjun's two: add a member, and show a group. Use what you know: GET or POST, a path, a body, a code. Two wishes might share a row.

> **Kabir:** I've got mine: `GET /group?id=1` to show a group, and `POST /addExpense` for adding a bill. Easy to read!
>
> **Arjun:** Readable, but it fights the conventions. Two things. A **path identifies** one record, so group 1 is `/groups/1`. A query string **filters** a list, so your "just the bills I paid" is `/groups/1/expenses?paid_by=Kabir`. And the method already says the action. `POST` to `/groups/1/expenses` *is* "add an expense", so `add` in the path says it twice.
>
> **Priya:** And starting every path with the group keeps the flat's bills out of Goa. That's my wish sorted.

Look at Arjun's paths: `/groups/1` is the Goa trip, and `/groups/2` would be Priya's flat. The word `groups` stays the same, but the number changes with the group you want. A part of the path that changes like that is a **path parameter**. In the contract, you write it as a name in curly brackets, a placeholder for whichever id comes in: `/groups/{group_id}`. It's a bit like a query parameter from step 4, but it sits inside the path, because it says *which* record.

<details>
<summary>Compare with the group's contract</summary><br/>

| What | Wish | Method | Path | Body | Answers |
| --- | --- | --- | --- | --- | --- |
| Make a group | Priya | `POST` | `/groups` | `{"name": "Goa trip"}` | `201` |
| Add a member | Arjun | `POST` | `/groups/{group_id}/members` | `{"name": "Arjun"}` | `201` |
| Show a group | Arjun | `GET` | `/groups/{group_id}` | | `200` |
| Add an expense | Kabir | `POST` | `/groups/{group_id}/expenses` | `{"description": "Villa", "amount": 30000, "paid_by": "Priya", "shared_by": ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]}` | `201` |
| List expenses | Kabir | `GET` | `/groups/{group_id}/expenses`, optionally `?paid_by=Kabir` | | `200` |
| Show balances | Meera, Rohan | `GET` | `/groups/{group_id}/balances` | | `200` |

</details>

1. Everyone builds against the same contract, so the group agrees on these exact paths. Where yours differ, copy the group's rows into `PLAN.md`.

> **Rohan:** What happens if someone adds Arjun twice? Or opens a group that doesn't exist?
>
> **Arjun:** Great questions. No answers yet 😄 Park them.
>
> **Rohan:** Then they're mine. Every open question gets an answer before the 1st.

1. Under **Open questions** in `PLAN.md`, write down Rohan's two questions, and any of your own. They'll get answered as the app gets built.

> **Meera:** I understood the whole app from one table. Who knew 😄

### ⌨️ Activity: put the plan in the code

> **Kabir:** One problem. How do I know what's built and what isn't? I don't want to report a bug on something nobody's started.
>
> **Arjun:** Easy. We put every row of the contract into the app *now*, as an empty endpoint. Then `/docs` shows the whole plan, and we fill them in one by one.

An empty endpoint like that is a **stub**. Start with "show a group", because you can try it straight from the address bar.

1. Add this, below `create_group()`:

    ```python
    @app.get("/groups/{group_id}")
    def get_group(group_id: int):
        """Shows one group and who's in it."""
        return {"you asked for group": group_id}
    ```

    `{group_id}` in the path is the placeholder, and the `group_id` parameter receives whatever is in that spot of the URL. The two names must match: that's how FastAPI knows to take it from the path. The `int` type hint works just like in step 4.

1. Start the server and open http://127.0.0.1:8000/groups/1. It answers `{"you asked for group":1}`. Change the `1` to `2`: same function, a different id. Now try `/groups/goa`: a `422`, because `goa` isn't a whole number.

> **Kabir:** Hang on. Nobody's made group 999. I bet it answers `200` for that too 🤨

1. Open http://127.0.0.1:8000/groups/999. Kabir wins: `200`, and `{"you asked for group":999}`.

> **Kabir:** If my phone said "Here's your group!" for a group that doesn't exist, I'd file that as a bug 🐞

Kabir's right: a stub that answers `200` pretends to work. A stub should answer with **501 Not Implemented**: "this is on the plan, but it isn't built yet". To answer with an error code yourself, you **raise** an `HTTPException`, and FastAPI turns it into an answer with your code and message. `raise` stops the function right there: nothing below it runs.

1. Add `HTTPException` to your import: `from fastapi import FastAPI, HTTPException`.

1. Replace the `return` in `get_group()`:

    ```python
        raise HTTPException(status_code=501, detail="Not built yet")
    ```

1. Open http://127.0.0.1:8000/groups/1 again: `{"detail":"Not built yet"}`. In `/docs`, `GET /groups/{group_id}` answers `501` too. Kabir knows to leave it alone.

1. Your turn: add stubs for the other four rows. Name them `add_member()`, `add_expense()`, `list_expenses()` and `get_balances()`, each with a one-line docstring, and each raising a `501`. The two `POST` rows make something new, so give them `status_code=201`, like `create_group()`.
    - `add_member()` needs a body shape, `NewMember`, with a `name`, like `NewGroup`.
    - `add_expense()` needs a body shape, `NewExpense`, with the four fields from the contract: `description: str`, `amount: float`, `paid_by: str`, and `shared_by: list[str]`, a list of names. Here pydantic pays off: it checks all four fields, and every name inside the list.
    - `list_expenses()` only needs `group_id` for now. Kabir's `paid_by` filter gets added when expenses are built.

1. Refresh `/docs`. Under `/health` and `/split`, there's the whole plan: the six rows of the contract. Try `POST /groups/{group_id}/members`: type `1` for `group_id`, send `{"name": "Arjun"}`, and it answers `501`. Its **Responses** section still lists `201`: that's the promise in the contract, and the `501` says it isn't kept yet. Scroll to **Schemas** and open `NewExpense`: your four fields, with `shared_by` as a list of text.

1. Run this step's tests. They check that your stubs match the contract and don't pretend to work. If one fails, its message says which row is off: fix it, and run them again.

    ```bash
    python -m pytest tests/test_step_06_app.py tests/test_step_06_why.py
    ```

> **Arjun:** There's the plan. Now there's a lot to build, and 2 weeks to rent day. Let's split it up.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. All this step's tests pass.

1. Commit and push. `PLAN.md` goes with it, so the group has your notes.

    ```bash
    git add -A
    git commit -m "Plan the app, with a stub for every endpoint"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 7.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`NameError: name 'HTTPException' is not defined`:** change the import to `from fastapi import FastAPI, HTTPException`.
- **`422` with `"Field required"` and `"query"` when you try a stub:** the name in `{}` doesn't match the function parameter, so FastAPI looks for it in the query string instead. `{group_id}` needs `group_id: int`.
- **A test says a path is missing:** compare the decorator's method and path with the group's contract, character by character. `/groups/{group_id}/expenses`, not `/groups/{id}/expense`.
- **A test says a stub pretends to work:** it still returns something. Make it `raise HTTPException(status_code=501, detail="Not built yet")`.
- **`list[str]` gives a `TypeError`:** you're on an older Python. The course needs Python 3.12 or newer (see the README).

</details>
