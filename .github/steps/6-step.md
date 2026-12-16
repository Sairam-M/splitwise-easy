## Step 6: Add the five friends

<!-- Kind of why (for authors): Trade-offs: 409 vs 422 for a request that clashes with existing data -->

The app can make groups, and says so with a 201. Back in the group chat:

> **Meera:** So the Goa group exists… but who's in it? 👀
>
> **Priya:** That matters more than it sounds. My villa only splits right if the app knows *exactly* who was in Goa. ₹30,000 ÷ 5, not ÷ 4, not ÷ 6.
>
> **Kabir:** And it had better not let anyone in twice. Last time a *bill* got counted twice in my copy of the sheet. I don't want a *person* counted twice 🙈
>
> **Arjun:** Deal. Let's add the five of us, then try to break it.

### ⌨️ Activity: put people in the group

1. In `create_group()`, give every new group an empty members list: `"members": []` next to its id and name.

1. Add a pydantic shape `NewMember` with a `name`, just like `NewGroup`.

> **Priya:** But add them to *which* group? There'll be Goa and the flat.
>
> **Arjun:** The group's id goes right into the path: `/groups/1/members` reads like a sentence, "the members of group 1". For the flat, it's `/groups/2/members`.

A part of the path that changes is a **path parameter**. Write it in curly brackets in the decorator, like `{group_id}`, and whatever is in that part of the URL is handed to the function parameter with the same name. Group ids are whole numbers, like the keys in `groups`, so it gets the `int` type hint.

1. Add the endpoint:

    ```python
    @app.post("/groups/{group_id}/members", status_code=201)
    def add_member(group_id: int, member: NewMember):
        """Adds one person to a group."""
    ```

    Fill in the body yourself: append the member's name to that group's `"members"` list, and return the group.

1. Start the server. In `/docs`, create the Goa trip (group 1). Then open `POST /groups/{group_id}/members`: `/docs` shows a `group_id` box for the path parameter and a body box for the member. Add the five friends to group 1, one body each: `{"name": "Arjun"}`, then Priya, Kabir, Meera and Rohan. Each answers `201`, and the last answer lists all five in `"members"`.

> **Priya:** Why `/groups/1/members`, and not `/members?group=1`, like `/split`?
>
> **Arjun:** `/split` works out an answer from inputs, so they go in the query string. Group 1 is one thing that already exists, so it goes in the path, the way a folder name goes in a file path. Anyway, now that all five of us are in, try Kabir's worry: add me again.

### ⌨️ Activity: count Arjun twice

1. Add `{"name": "Arjun"}` again. It answers `201`, and `"members"` now has six names, two of them Arjun.

> **Priya:** Wait, if that gets in, the Goa group has *six* people. Then my villa splits ₹5,000 each instead of ₹6,000, and Arjun pays two shares 😑
>
> **Kabir:** It's the dinner all over again, just with a person! Can't the app just say no?
>
> **Arjun:** It can. But with which status code?
>
> **Kabir:** 422? That's the "bad input" one, right?
>
> **Arjun:** Close, but the input's fine: it has a `name`, and it's text, so pydantic was right to let it through. The problem is it *clashes* with who's already in the group. That's **409 Conflict**: a valid request that clashes with what the server already holds.
>
> **Priya:** And only our code knows who's in the group, so only our code can check.
>
> **Rohan:** Make it catch the sneaky ones too. When I copy names out of the sheet I get " Arjun" with a space in front. And Kabir types everything in caps lock.
>
> **Kabir:** THAT WAS ONE TIME.
>
> **Arjun:** 😂 Then compare cleaned-up names: `name.strip().lower()` turns `" Arjun"` and `"ARJUN"` into `"arjun"`.

### ⌨️ Activity: refuse duplicates

1. In `add_member()`, before the append, check whether the new name, cleaned up, matches any existing member's name, cleaned up. If it does, raise the code Arjun named. To answer with an error code yourself, **raise** an `HTTPException` (`raise` is how Python stops a function with an error, and FastAPI turns this one into an answer with your code and message):

    ```python
    raise HTTPException(status_code=409, detail="Arjun is already in this group")
    ```

    Import it next to `FastAPI`: `from fastapi import FastAPI, HTTPException`. Make the `detail` use the actual name.

1. Saving restarted the app, so create the Goa trip again and add `{"name": "Arjun"}`: `201`.

1. Now try all three of the friends' versions: `{"name": "Arjun"}`, Rohan's `{"name": " Arjun"}` (with a space before the `A`) and Kabir's `{"name": "ARJUN"}`. All three are refused with `409` and your message. Add `{"name": "Priya"}`: `201`, and `"members"` shows Arjun once and Priya.

> **Priya:** If it says no to all three, the villa stays ₹6,000 each and Arjun pays once 🙌
>
> **Meera:** Hmm. And how do *I* check who's in Goa, without adding someone? 🤔
>
> **Arjun:** Good question. Right now you can't. Next step.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests.

    ```bash
    python -m pytest tests/test_step_06_app.py tests/test_step_06_why.py
    ```

    All the tests pass.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Add members, without counting anyone twice"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 7.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`KeyError: 'members'`:** `create_group()` isn't giving new groups `"members": []`. Check that line.
- **Writing `add_member()`:** `groups[group_id]["members"].append(member.name)`, then `return groups[group_id]`.
- **`KeyError: 1`:** group 1 doesn't exist yet. Saving restarted the app, so create the Goa trip again first.
- **Checking for duplicates:** loop over `groups[group_id]["members"]` and compare each one with `.strip().lower()` on both sides. Python's `any(...)` can do it in one line, but a plain `for` loop is fine.
- **`"Arjun"` is refused but `" Arjun"` gets in:** clean up *both* names before comparing, not just the new one.
- **`NameError: name 'HTTPException' is not defined`:** the import is missing at the top of `app/main.py`.

</details>
