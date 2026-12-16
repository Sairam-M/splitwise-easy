## Step 7: Add the five friends

<!-- Kind of why (for authors): Trade-offs: 409 vs 422 for a request that clashes with existing data -->

Groups can be made and shown. Back in the group chat:

> **Arjun:** Next up: a group needs its people. Goa is the five of us.
>
> **Kabir:** And please, nobody gets counted twice this time. Remember my beach-shack dinner in the sheet? 😅
>
> **Arjun:** Fair. Watch out for me too: my phone types " arjun" half the time, with a space and no capital 🙄

### ⌨️ Activity: give groups members

1. In `create_group()`, give every new group an empty members list:

    ```python
    groups[group_id] = {"id": group_id, "name": group.name, "members": []}
    ```

1. Add a body shape for a new member, next to `NewGroup`:

    ```python
    class NewMember(BaseModel):
        name: str
    ```

1. Add an endpoint that adds one member to a group. The URL reads like a sentence: the members *of* group `{group_id}`.

    ```python
    @app.post("/groups/{group_id}/members", status_code=201)
    def add_member(group_id: int, member: NewMember):
        """Adds one person to a group."""
        # TODO: if the group doesn't exist, raise the same 404 as get_group()
        groups[group_id]["members"].append(member.name)
        return groups[group_id]
    ```

1. Replace the `TODO` with the 404 check. It's the same check you wrote in step 6.

1. Start the server. In `/docs`, create the Goa trip, then use `POST /groups/{group_id}/members` five times with `group_id` `1`, one body each: `{"name": "Arjun"}`, then Priya, Kabir, Meera and Rohan the same way. Each answers `201`, and the last one shows all five names in `"members"`.

1. Open http://127.0.0.1:8000/groups/1. The five friends are there.

### ⌨️ Activity: count someone twice

Kabir's worry is fair: in step 1, his dinner counted twice made his copy of the sheet say Arjun was owed ₹100 instead of ₹1,300. Try the mistakes the friends will make.

1. First, a broken body: send `{}` to `POST /groups/{group_id}/members` for group 1. You get `422`, `"Field required"`, like in step 5.

1. Now add Arjun again: `{"name": "Arjun"}`. It answers `201`, and `"members"` has six names, two of them Arjun.

1. And Arjun's phone: `{"name": " arjun"}`, with a space before the `a`. Seven members.

Once expenses arrive, splitting Priya's ₹30,000 villa in this group would make each share ₹4,285.71 instead of ₹6,000, and charge Arjun twice. The duplicate dinner all over again, now inside the app.

### 📖 Theory: 409 Conflict

The app should refuse a name that's already there. But with which status code?

- Not **422**. That's what `{}` got: the body itself was broken. `{"name": "Arjun"}` is a fine body, and FastAPI was right to let it through.
- It's **409 Conflict**: the request is valid on its own, but it clashes with what the server already holds.

The check is yours to write, because only your code knows who's already in the group. To compare names fairly, compare a cleaned-up version of each: `name.strip().lower()` turns `" Arjun"` and `"ARJUN"` into `"arjun"`.

### ⌨️ Activity: refuse duplicates

1. In `add_member()`, after the 404 check and before the `append`, check whether the new name, cleaned up, matches any existing member's name, cleaned up. If it does, raise an `HTTPException` with the status code that fits (see above) and a helpful `detail`, like `"Arjun is already in this group"`.

1. Saving restarted the app, so create the Goa trip again, and add `{"name": "Arjun"}`: `201`.

1. Add `{"name": "Arjun"}` again, then `{"name": " arjun"}`. Both are refused with your message. Open `/groups/1`: Arjun is there once.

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
- **Checking for duplicates:** loop over `groups[group_id]["members"]` and compare each one with `.strip().lower()` on both sides. Python's `any(...)` can do it in one line, but a plain `for` loop is fine.
- **`"Arjun"` is refused but `" arjun"` gets in:** clean up *both* names before comparing, not just the new one.

</details>
