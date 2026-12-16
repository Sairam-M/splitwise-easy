## Step 6: Show a group

<!-- Kind of why (for authors): Trade-offs: 404 vs a 500 or an empty 200 for something that doesn't exist -->

The app can make groups now. Back in the group chat:

> **Meera:** So the app will hold Goa *and* your flat? I only care about Goa 😅 When it's on my phone, can I get a link to just our trip?
>
> **Priya:** Like how every WhatsApp group has its own link! Open it, and you only see that group.
>
> **Arjun:** Exactly that. Every group gets its own address: `/groups/1` for Goa, `/groups/2` for the flat. Same endpoint, just a different number at the end. Let's build it.

### ⌨️ Activity: one link per group

1. Add this endpoint to `app/main.py`. The `{group_id}` in the path is a **path parameter**: that part of the URL is handed to the function parameter with the same name. Replace the `...` with that parameter. Group ids are whole numbers, like the keys in `groups`, so give it that type hint.

    ```python
    @app.get("/groups/{group_id}")
    def get_group(...):
        """Shows one group."""
        return groups[group_id]
    ```

1. Start the server and create the Goa trip and `Flat 4B` in `/docs`. Then open http://127.0.0.1:8000/groups/1 in your browser: `{"id":1,"name":"Goa trip"}`. That's Meera's link. And http://127.0.0.1:8000/groups/2 is Priya and Rohan's flat. (If you get `KeyError: '1'` instead, the type hint is missing.)

> **Priya:** Why not `/groups?id=1`, like `/split`?
>
> **Arjun:** `/split` works out an answer from inputs, so they go in the query string. `/groups/1` names one thing that already exists, so the name goes in the path, like a WhatsApp group link. Both are GETs, both just ask.
>
> **Kabir:** Ooh, let me send Meera the Goa link then. `/groups/0`? Computers count from zero, right? 🤓
>
> **Arjun:** Not ours, Kabir 😂 But people will share wrong links all the time. What does the app even do with that? Try it.

### ⌨️ Activity: follow Kabir's link

1. Open Kabir's link: http://127.0.0.1:8000/groups/0. You get `Internal Server Error`, and the terminal ends in `KeyError: 0`. There's no key `0` in the dictionary, and nothing in your code handled that. Step 4 said your code would one day handle errors like this itself. Here it is.

> **Arjun:** Yep, a crash. A 500.
>
> **Meera:** So one typo and I get told *the server broke*? 😬 I'd think the whole app was down, when it's just a wrong number.
>
> **Kabir:** Couldn't it just send back nothing, `{}`, with a 200?
>
> **Arjun:** Then Meera's phone would happily show an empty group with no name, and she'd wonder where Goa went. Nothing broke, and the group isn't empty: it just doesn't exist. That's a **404**, so the phone can say "Group not found, check your link".

404 isn't only for URLs with no endpoint, like `/hello`. It also fits a URL that reaches an endpoint, but asks for something that isn't there. To answer with an error code yourself, **raise** an `HTTPException`. `raise` is how Python stops a function with an error, and FastAPI turns this one into an answer with your status code and message:

```python
raise HTTPException(status_code=404, detail="Group not found")
```

### ⌨️ Activity: say "not found"

1. Import `HTTPException` next to `FastAPI` at the top of `app/main.py`: `from fastapi import FastAPI, HTTPException`.

1. In `get_group()`, before the `return`, check whether `group_id` is in `groups`. (`group_id in groups` is `True` when the dictionary has that key.) If it isn't, raise the 404.

1. Saving restarted the app, so create the Goa trip and `Flat 4B` again. Then follow Kabir's link, `/groups/0`: you get `{"detail":"Group not found"}`, and the terminal shows `404 Not Found`. `/groups/1` and `/groups/2` still work.

> **Meera:** "Group not found, check your link" 👍 Much better than "the server broke".
>
> **Arjun:** Next, the Goa group needs its five people in it.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests.

    ```bash
    python -m pytest tests/test_step_06_app.py tests/test_step_06_why.py
    ```

    All the tests pass.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Show a group, or say it's not found"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 7.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`NameError: name 'HTTPException' is not defined`:** the import is missing at the top of `app/main.py`.
- **`/groups/1` gives `Internal Server Error` with `KeyError: '1'`**, or **always says `Group not found`:** `group_id` needs a type hint. Without one, it arrives as the text `"1"`, like the URL values in step 4, and the dictionary's keys are numbers.
- **Still `Internal Server Error` for `/groups/0`:** the check has to come *before* `return groups[group_id]`. Python's `in` tells you whether a key is in a dictionary.
- **`/groups/1` says `Group not found` but you created it:** you saved after creating it, so the app restarted and forgot. Create it again.

</details>
