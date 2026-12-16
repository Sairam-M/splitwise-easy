## Step 5: Make the trip group

<!-- Kind of why (for authors): Trade-offs: 201 vs 200 when something is created -->

`/split` works, and it's pushed. Back in the group chat:

> **Priya:** Rohan and I want this for our flat bills too. But please don't mix our electricity bill into Goa 😂
>
> **Arjun:** Fair! So the app needs **groups**: "Goa trip", "Flat 4B", each with its own people and expenses. First thing: the app has to be able to make one.

### ⌨️ Activity: a URL that makes something

1. In `app/main.py`, add these lines below your imports. `groups` is an ordinary dictionary: it will hold every group, by its id.

    ```python
    from pydantic import BaseModel

    groups = {}


    class NewGroup(BaseModel):
        name: str
    ```

    `NewGroup` describes the shape of some data. You don't need to know classes for this course: read it as "a NewGroup has a `name`, which is text". `BaseModel` comes from **pydantic**, the library FastAPI uses to check inputs. It's what gave you the 422s in step 4.

1. Add this endpoint at the bottom. Notice it says `@app.post`, not `@app.get`.

    ```python
    @app.post("/groups")
    def create_group(group: NewGroup):
        """Creates a group, like "Goa trip"."""
        group_id = len(groups) + 1
        groups[group_id] = {"id": group_id, "name": group.name}
        return groups[group_id]
    ```

1. Start the server and open http://127.0.0.1:8000/groups in your browser. You get `{"detail":"Method Not Allowed"}`, and the server's terminal shows `405 Method Not Allowed`.

### 📖 Theory: methods

The endpoint is there, so why "not allowed"? Every request carries a **method** along with its URL, and the method says what kind of request it is:

- **GET** asks for something and changes nothing. `/health` and `/split` are GETs: ask them a hundred times and nothing on the server changes.
- **POST** creates something new. Making a group changes what the server holds, so it's a POST.

Your browser's address bar only ever sends GET, and this endpoint only answers POST. Hence the 405. To send a POST, use the `/docs` page.

### ⌨️ Activity: create the Goa trip

1. Open http://127.0.0.1:8000/docs and open `POST /groups`. Click **Try it out**. There's a **Request body** box with an example in it.

1. Replace the example with `{}` and click **Execute**. Under **Server response** you get `422`, and the body says `"msg": "Field required"` for `name`.

The **request body** is where the data for something new travels, as JSON, instead of in the URL. FastAPI checked yours against `NewGroup`, found no `name`, and refused it before `create_group()` ran, just like the 422s in step 4.

1. Now send a real one: `{"name": "Goa trip"}`. You get `{"id": 1, "name": "Goa trip"}`, with code `200`. That's how `group.name` works in your function: FastAPI handed it the checked body as `group`.

1. Send `{"name": "Flat 4B"}` too. That's group 2.

> **Priya:** When Meera's phone makes a group one day, how will it know the group really got made, and not just that the request went through?
>
> **Arjun:** There's a status code for exactly that: **201 Created**. 200 just means "OK". 201 means "OK, and something new exists now", so the phone could show "Group created! 🎉" from the code alone. The decorator takes a `status_code=` to set it.

1. Make `POST /groups` answer `201`, and save.

1. Saving restarts the app, so `groups` is empty again. Create the Goa trip again in `/docs`: the code is now `201`. Under **Responses**, `201` has replaced `200` too.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests.

    ```bash
    python -m pytest tests/test_step_05_app.py tests/test_step_05_why.py
    ```

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Create trip groups"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 6.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`NameError: name 'BaseModel' is not defined`:** the pydantic import is missing at the top of `app/main.py`.
- **`/docs` won't send your body, or shows an error:** check it's valid JSON, with double quotes: `{"name": "Goa trip"}`.
- **Setting the code:** it goes inside the decorator's brackets, after the path: `@app.post("/groups", status_code=...)`.
- **Group ids keep restarting at 1:** that's expected. Each save restarts the app and empties `groups`.

</details>
