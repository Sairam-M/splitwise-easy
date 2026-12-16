## Step 7: Your part of the plan

<!-- Kind of why (for authors): Trade-offs: 409 vs 422 for a request that clashes with existing data, and 404 vs a 500 or an empty 200 for something that doesn't exist -->

The plan is in `PLAN.md`, and the group has read it. Back in the group chat:

> **Priya:** 13 days to rent day 😬
>
> **Arjun:** Then let's split the work. I'll start on expenses, if work lets me this week 🤞 Priya, you check every number adds up. Meera, you're our user: nothing's done until you say it works for you. Rohan's already got the open questions.
>
> **Kabir:** And me? 👀
>
> **Arjun:** You break things anyway, so make it official: you're our tester. Try to break whatever gets built, and report what you find.
>
> **Kabir:** Finally, a job I was born for 😈
>
> **Arjun:** And you took the notes, so you know the plan best: members and the group page are yours. Rohan's two open questions get answered there.

### ⌨️ Activity: build "put people in a group"

Your first row of the contract: `POST /groups/{group_id}/members`, with a body like `{"name": "Arjun"}`.

1. In `create_group()`, give every new group an empty members list: `"members": []` next to its id and name.

1. Add a `NewMember` shape with a `name`, like `NewGroup`.

1. Add the endpoint, below `create_group()`:

    ```python
    @app.post("/groups/{group_id}/members", status_code=201)
    def add_member(group_id: int, member: NewMember):
        """Adds one person to a group."""
    ```

    The path has the blank from the plan, `{group_id}`, and the function has a parameter with the same name. That's how FastAPI fills it in: whatever number is in that spot of the URL arrives as `group_id`. The names must match. The `int` type hint works just like in step 4, and `member` is the body, like `group` in `create_group()`.

1. Your turn: write the body of `add_member()`. Append the member's name to that group's `"members"` list, and return the group.

1. Start the server. In `/docs`, create the Goa trip (group 1). Then open `POST /groups/{group_id}/members`, type `1` for `group_id`, and add the five friends, one body each: `{"name": "Arjun"}`, then Priya, Kabir, Meera and Rohan. Each answers `201`, and the last answer lists all five in `"members"`.

> **Kabir:** 🐞 **Bug report #1**
> **Try:** add Arjun to Goa a second time.
> **Expected:** the app says no.
> **I bet you get:** `201`, and he's in twice.
>
> **Arjun:** Only one way to find out. Reproduce it before you fix it: that's how you know you've fixed the right thing.

### ⌨️ Activity: reproduce bug #1

1. Add `{"name": "Arjun"}` to group 1 again. It answers `201`, and `"members"` now has six names, two of them Arjun.

> **Priya:** Six people in Goa? Then my ₹30,000 villa splits ₹5,000 each instead of ₹6,000, and Arjun pays two shares 😑
>
> **Rohan:** That's my first open question. What *should* the app answer?

1. Before the group weighs in: under **Open questions** in `PLAN.md`, write next to "someone added twice" the code you think the app should answer, and why. You've met 200, 201, 404, 405, 422 and 500.

> **Kabir:** A 422, surely? That's the "bad input" one.
>
> **Arjun:** Close, but the input's fine: it has a `name`, and it's text, so pydantic was right to let it through. The problem is it *clashes* with who's already in the group. That's **409 Conflict**: a valid request that clashes with what the server already holds. And only our code knows who's in the group, so only our code can check.

### ⌨️ Activity: fix bug #1

To answer with an error code yourself, you **raise** an `HTTPException`. FastAPI turns it into an answer with your code and message, and `raise` stops the function right there: nothing below it runs, so Arjun never gets appended.

```python
raise HTTPException(status_code=409, detail=f"{member.name} is already in this group")
```

The `f` before the quotes lets you put a variable inside `{}`, so the message names the person.

1. Add `HTTPException` to your import: `from fastapi import FastAPI, HTTPException`.

1. In `add_member()`, before the append, check whether the name is already in that group's members. If it is, raise the `409` above.

1. Saving restarted the app, so create the Goa trip again and add Arjun: `201`. Add Arjun again: `409`, with your message.

1. Check your answer under **Open questions**. If you wrote something else, change it to `409`, and keep a note of why.

> **Meera:** Okay, my turn. I'm not paying anyone anything until I can *see* who's in Goa. A link I can open, with the names on it 👀

### ⌨️ Activity: build "see who's in a group"

1. Your turn: add `GET /groups/{group_id}` from the contract. Call the function `get_group()`, give it a one-line docstring, and return that group from `groups`.

1. Saving emptied `groups`, so create the Goa trip and add Meera and Rohan. Then open http://127.0.0.1:8000/groups/1 in your browser: `{"id":1,"name":"Goa trip","members":["Meera","Rohan"]}`. That's the Goa group's own link.

> **Kabir:** 🐞 **Bug report #2**
> **Try:** open `/groups/0`. Computers count from zero, right? 🤓
> **Expected:** something sensible.
> **I bet you get:** a crash.
>
> **Arjun:** Not our zero, Kabir 😂 Reproduce it.

### ⌨️ Activity: reproduce bug #2

1. Open http://127.0.0.1:8000/groups/0. You get `Internal Server Error`, and the terminal ends in `KeyError: 0`. There's no key `0` in the dictionary, and nothing in your code handled that.

1. That's Rohan's second open question. Before you read on, write next to "group doesn't exist" in `PLAN.md` what the app should answer instead.

> **Meera:** So one typo and I'd get told *the server broke*? 😬 I'd think the whole app was down, when it's just a wrong number.
>
> **Kabir:** Couldn't it just send back nothing, `{}`, with a 200?
>
> **Arjun:** Then Meera's phone would happily show an empty group with no name and nobody in it, and she'd wonder where Goa went. Nothing broke, and the group isn't empty: it just doesn't exist. That's a **404**, so the phone can say "Group not found, check your link".

404 isn't only for URLs with no endpoint, like `/hello`. It also fits a URL that reaches an endpoint, but asks for something that isn't there.

### ⌨️ Activity: fix bug #2

1. In `get_group()`, before the `return`, check whether `group_id` is in `groups` (`group_id in groups` is `True` when the dictionary has that key). If it isn't, raise a `404` with the detail `"Group not found"`.

1. `add_member()` has the same gap: adding someone to group `0` crashes too. Put the same check at the start of it.

1. Saving restarted the app, so create the Goa trip. Now `/groups/0` answers `{"detail":"Group not found"}`, adding Meera to group `0` answers `404`, and adding Meera to group `1` answers `201`.

1. Check your second answer in `PLAN.md`: "group doesn't exist" is a `404`.

> **Rohan:** Both questions answered. Ticking them off ✔️

### ⌨️ Activity: Meera signs off

1. Meera's already in group 1. Add the other four, then open http://127.0.0.1:8000/groups/1.

> **Meera:** If that's the five of us, once each, then the group's right. Signed off ✅ But a list of names isn't what I owe. Show me *that*, and I'll pay. Not a rupee before 😤
>
> **Priya:** 12 days 😬
>
> **Kabir:** And I'll be back with more bugs 😈

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests.

    ```bash
    python -m pytest tests/test_step_07_app.py tests/test_step_07_why.py
    ```

    The tests are Meera's checklist, written down: five names, nobody twice, and a sensible answer for a group that isn't there. All of them pass.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Members and the group page, with 409 and 404"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 8.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`422` with `"Field required"` and `"query"`:** the name in `{}` doesn't match the function parameter, so FastAPI looks for it in the query string instead. `{group_id}` needs `group_id: int`.
- **`NameError: name 'HTTPException' is not defined`:** change the import to `from fastapi import FastAPI, HTTPException`.
- **`KeyError: 'members'`:** `create_group()` isn't giving new groups `"members": []`. Check that line.
- **Filling in `add_member()`:** `groups[group_id]["members"].append(member.name)`, then `return groups[group_id]`.
- **`KeyError: 1` when adding:** group 1 doesn't exist yet. Saving restarted the app, so create the Goa trip again first.
- **The duplicate check:** `if member.name in groups[group_id]["members"]:` comes before the append.
- **Still `Internal Server Error` for `/groups/0`:** the 404 check has to come *before* `return groups[group_id]`.
- **`/groups/1` says `Group not found` but you created it:** you saved after creating it, so the app restarted and forgot. Create it again.

</details>
