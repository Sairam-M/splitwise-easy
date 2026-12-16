## Step 7: Show a group

<!-- Kind of why (for authors): Trade-offs: 404 vs a 500 or an empty 200 for something that doesn't exist -->

The five friends can be added, each exactly once. Back in the group chat:

> **Priya:** Okay, villa money! ₹6,000 each please 🙏
>
> **Meera:** ₹6,000 is only right if it's ÷ 5. After all that Arjun-twice chaos, I want to see the list before I pay. Who's actually in Goa? 👀
>
> **Kabir:** Trust issues 😂
>
> **Meera:** Earned ones.
>
> **Arjun:** Fair. Right now the only time anyone sees the members is in the answer when someone gets *added*. The group needs its own page.
>
> **Priya:** Like how every WhatsApp group has its own link! Open it, and you see that group and who's in it.
>
> **Arjun:** Exactly. `/groups/1` for Goa, `/groups/2` for the flat. Same endpoint, a different number at the end.

### ⌨️ Activity: one link per group

You know everything this needs: a GET, and a path parameter like `{group_id}` in `/groups/{group_id}/members`.

1. Add an endpoint that answers `GET /groups/{group_id}` with that group. Call it `get_group()`, give it a docstring, and return the group from `groups`.

1. Start the server. In `/docs`, create the Goa trip and add Meera and Rohan to it. Then open http://127.0.0.1:8000/groups/1 in your browser: `{"id":1,"name":"Goa trip","members":["Meera","Rohan"]}`. That's Meera's link, and Rohan is in it.

> **Kabir:** When this is on our phones, I'll be the one sending everyone `/groups/0`. Computers count from zero, right? 🤓
>
> **Arjun:** Not ours, Kabir 😂 And there's no group 0. My bet: it crashes. Try Kabir's link before he sends it for real.

### ⌨️ Activity: follow Kabir's link

1. Open Kabir's link: http://127.0.0.1:8000/groups/0. You get `Internal Server Error`, and the terminal ends in `KeyError: 0`. There's no key `0` in the dictionary, and nothing in your code handled that.

> **Meera:** So one typo and I'd get told *the server broke*? 😬 I'd think the whole app was down, when it's just a wrong number.
>
> **Kabir:** Couldn't it just send back nothing, `{}`, with a 200?
>
> **Arjun:** Then Meera's phone would happily show an empty group with no name and nobody in it, and she'd wonder where Goa went. Nothing broke, and the group isn't empty: it just doesn't exist. That's a **404**, so the phone can say "Group not found, check your link".

404 isn't only for URLs with no endpoint, like `/hello`. It also fits a URL that reaches an endpoint but asks for something that isn't there. You raise it the same way as the 409 in step 6, with `HTTPException` and `status_code=404`.

### ⌨️ Activity: say "not found"

1. In `get_group()`, before the `return`, check whether `group_id` is in `groups`. (`group_id in groups` is `True` when the dictionary has that key.) If it isn't, raise a 404 with the detail `"Group not found"`.

1. Saving restarted the app, so create the Goa trip again. Follow Kabir's link, `/groups/0`: you get `{"detail":"Group not found"}`, and the terminal shows `404 Not Found`. `/groups/1` still works.

> **Arjun:** Hmm, and what if Kabir *adds* someone using his wrong link?

1. In `/docs`, add `{"name": "Kabir"}` to group `0`. Another `Internal Server Error`, with `KeyError: 0`: `add_member()` has the same gap.

1. Put the same 404 check at the start of `add_member()`.

1. Saving restarted the app again, so create the Goa trip. Adding to group `0` now answers `404`, and adding to group `1` answers `201`.

> **Meera:** So my phone would say "Group not found, check your link" 👍 Much better than "the server broke". Now, the list please!

### ⌨️ Activity: show Meera the list

1. Add the five friends to group 1: Arjun, Priya, Kabir, Meera and Rohan.

1. Open http://127.0.0.1:8000/groups/1. You get the Goa trip, with exactly five names in `"members"`.

> **Meera:** If that's five names, it's ÷ 5, and ₹6,000 is right. Paying tonight, Priya 💸
>
> **Priya:** 🙌

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests.

    ```bash
    python -m pytest tests/test_step_07_app.py tests/test_step_07_why.py
    ```

    All the tests pass.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Show a group, or say it's not found"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 8.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **Writing `get_group()`:** the decorator is `@app.get("/groups/{group_id}")`, and the function takes `group_id: int`, like `add_member()`. Then `return groups[group_id]`.
- **`/groups/1` gives `KeyError: '1'`**, or **always says `Group not found`:** `group_id` needs the `int` type hint. Without it, the id arrives as the text `"1"`, and the dictionary's keys are numbers.
- **Still `Internal Server Error` for `/groups/0`:** the check has to come *before* `return groups[group_id]`.
- **`/groups/1` says `Group not found` but you created it:** you saved after creating it, so the app restarted and forgot. Create it again.

</details>
