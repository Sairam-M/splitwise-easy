## Step 7: Add the five friends

<!-- Kind of why (for authors): Trade-offs: 409 vs 422 for a request that clashes with existing data -->

Every group has its own link now. Back in the group chat:

> **Meera:** So the Goa group exists… but who's in it? 👀
>
> **Priya:** That matters more than it sounds. My villa only splits right if the app knows *exactly* who was in Goa. ₹30,000 ÷ 5, not ÷ 4, not ÷ 6.
>
> **Kabir:** And it had better not let anyone in twice. Last time a *bill* got counted twice in my copy of the sheet. I don't want a *person* counted twice 🙈
>
> **Arjun:** Deal. Let's add the five of us, then try to break it.

### ⌨️ Activity: put people in the group

You've met every piece of this before: a dictionary, a pydantic shape, a POST that answers 201, and a 404 check.

1. In `create_group()`, give every new group an empty members list: `"members": []` next to its id and name.

1. Add a pydantic shape `NewMember` with a `name`, just like `NewGroup`.

1. Add an endpoint that adds one member to a group. The URL reads like a sentence, "the members of group 1":

    ```python
    @app.post("/groups/{group_id}/members", status_code=201)
    def add_member(group_id: int, member: NewMember):
        """Adds one person to a group."""
    ```

    Fill in the body yourself: if the group doesn't exist, raise the same 404 as `get_group()`. Otherwise append the member's name to the group's `"members"` list, and return the group.

1. Start the server. In `/docs`, create the Goa trip, then add the five friends to group 1, one body each: `{"name": "Arjun"}`, then Priya, Kabir, Meera and Rohan. Each answers `201`, and the last answer lists all five in `"members"`.

> **Arjun:** Once all five of us are in, try Kabir's worry: add me again.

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

1. In `add_member()`, after the 404 check and before the append, check whether the new name, cleaned up, matches any existing member's name, cleaned up. If it does, raise an `HTTPException` with the code Arjun named and a friendly `detail`, like `"Arjun is already in this group"`.

1. Saving restarted the app, so create the Goa trip again and add `{"name": "Arjun"}`: `201`.

1. Now try all three of the friends' versions: `{"name": "Arjun"}`, Rohan's `{"name": " Arjun"}` (with a space before the `A`) and Kabir's `{"name": "ARJUN"}`. All three are refused with your message. Open http://127.0.0.1:8000/groups/1: Arjun is there once.

> **Priya:** If it says no to all three, the villa stays ₹6,000 each and Arjun pays once 🙌
>
> **Arjun:** Next up: the actual expenses.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests.

    ```bash
    python -m pytest tests/test_step_07_app.py tests/test_step_07_why.py
    ```

    All the tests pass.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Add members, without counting anyone twice"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 8.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`KeyError: 'members'`:** `create_group()` isn't giving new groups `"members": []`. Check that line.
- **Writing `add_member()`:** the 404 check is the same `if group_id not in groups:` as in `get_group()`. Then `groups[group_id]["members"].append(member.name)`, and `return groups[group_id]`.
- **Checking for duplicates:** loop over `groups[group_id]["members"]` and compare each one with `.strip().lower()` on both sides. Python's `any(...)` can do it in one line, but a plain `for` loop is fine.
- **`"Arjun"` is refused but `" arjun"` gets in:** clean up *both* names before comparing, not just the new one.

</details>
