## Step 6: Show a group

<!-- Kind of why (for authors): Trade-offs: which status code fits. 201 vs 200 for a create, and 404 vs a 500 or an empty 200 for something that doesn't exist -->

The app can make groups now. Back in the group chat:

> **Kabir:** Nice. But it has to be able to show a group back, or how would anyone know it's really there?
>
> **Arjun:** Agreed. Each group gets its own URL: `/groups/1` for the Goa trip, `/groups/2` for the flat. But first, one convention we skipped. When a POST makes something new, it should say so.

### ⌨️ Activity: say "created"

Creating a group answers `200`, the same code `/split` gets, though `/split` creates nothing. There's a code for "it worked, and something new exists now": **201 Created**. Meera's phone app could show "Group created! 🎉" from the code alone. The decorator takes a `status_code=` to set it.

1. Make `POST /groups` answer `201`.

1. Start the server and refresh `/docs`. Under `POST /groups`, **Responses** now lists `201` instead of `200`. Create the Goa trip, then `Flat 4B`: both answer `201`, as groups 1 and 2.

### 📖 Theory: path parameters

In `/groups/1`, the `1` is part of the path itself. A **path parameter** is a part of the path that changes, written in the decorator in curly brackets:

```python
@app.get("/groups/{group_id}")
```

Whatever is in that part of the URL is passed to the function parameter with the same name.

Path or query parameter? A path parameter names *which thing* you want: `/groups/1` is group 1. A query parameter is an input to a question, like `amount` and `people` for `/split`.

### ⌨️ Activity: read it back

1. Add this endpoint to `app/main.py`. Replace the `...` with the function's parameter, with the type hint you'd expect an id to have.

    ```python
    @app.get("/groups/{group_id}")
    def get_group(...):
        """Shows one group."""
        return groups[group_id]
    ```

1. Saving restarted the app, so create the Goa trip and `Flat 4B` again in `/docs`. Then open http://127.0.0.1:8000/groups/1 in your browser: `{"id":1,"name":"Goa trip"}`. And http://127.0.0.1:8000/groups/2: the flat.

> **Arjun:** Works! Now, someone's going to mistype a group number. Try `/groups/99` and see what they'd get.

1. Open http://127.0.0.1:8000/groups/99. You get `Internal Server Error`, and the terminal ends in `KeyError: 99`. There's no key `99` in the dictionary, and nothing in your code handled that. This is the moment step 4 promised: time to handle an error yourself.

> **Meera:** So one typo and the whole app breaks? 😬
>
> **Arjun:** It shouldn't. A 500 says "the server broke", but nothing broke. Group 99 just doesn't exist. That's a 404.
>
> **Kabir:** Or it could just send back nothing, `{}`, with a 200?
>
> **Arjun:** Then Meera's phone would happily show an empty group with no name. A 404 says "there's nothing here", so the phone can say "Group not found" instead.

### 📖 Theory: answering with an error

404 isn't only for URLs with no endpoint, like `/hello`. `/groups/99` does reach `get_group()`, but there's no group 99, so "not found" is the honest answer.

To answer with an error code yourself, **raise** an `HTTPException`. `raise` is how Python stops a function with an error, and FastAPI turns this one into an answer with your status code and message:

```python
raise HTTPException(status_code=404, detail="Group not found")
```

### ⌨️ Activity: say "not found"

1. Import `HTTPException` next to `FastAPI` at the top of `app/main.py`: `from fastapi import FastAPI, HTTPException`.

1. In `get_group()`, before the `return`, check whether `group_id` is in `groups`. If it isn't, raise the 404.

1. Saving restarted the app, so create the Goa trip again. Then open `/groups/99`: you get `{"detail":"Group not found"}`, and the terminal shows `404 Not Found`. `/groups/1` still shows the Goa trip.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests.

    ```bash
    python -m pytest tests/test_step_06_app.py tests/test_step_06_why.py
    ```

    All the tests pass.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Say created, show a group, or say it's not found"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 7.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **Setting the code:** it goes inside the decorator's brackets, after the path: `@app.post("/groups", status_code=...)`.
- **`NameError: name 'HTTPException' is not defined`:** the import is missing at the top of `app/main.py`.
- **`/groups/1` gives `Internal Server Error` with `KeyError: '1'`**, or **always says `Group not found`:** `group_id` needs a type hint. Without one, it arrives as the text `"1"`, like the URL values in step 4, and the dictionary's keys are numbers.
- **Still `Internal Server Error` for `/groups/99`:** the check has to come *before* `return groups[group_id]`. Python's `in` tells you whether a key is in a dictionary.
- **`/groups/1` says `Group not found` but you created it:** you saved after creating it, so the app restarted and forgot. Create it again.

</details>
