## Step 5: Make the trip group

<!-- Kind of why (for authors): Trade-offs: request body vs query string for data that creates something, and 201 vs 200 -->

`/split` works, and it's pushed. Back in the group chat:

> **Priya:** Rohan and I want this for our flat bills too. But please don't mix our electricity bill into Goa 😂
>
> **Arjun:** Fair! So the app needs **groups**: "Goa trip", "Flat 4B", each with its own people and expenses. First thing: the app has to be able to make one.
>
> **Meera:** And one day I can do that from my phone? 📱
>
> **Arjun:** That's the plan: an app on your phone that calls these same URLs, instead of a browser.

### ⌨️ Activity: a URL that makes something

1. In `app/main.py`, add a dictionary below your imports. It will hold every group, by its id.

    ```python
    groups = {}
    ```

1. Add this endpoint at the bottom. It takes the group's name as a query parameter, just like `/split` in step 4. But notice it says `@app.post`, not `@app.get`.

    ```python
    @app.post("/groups")
    def create_group(name: str):
        """Creates a group, like "Goa trip"."""
        group_id = len(groups) + 1
        groups[group_id] = {"id": group_id, "name": name}
        return groups[group_id]
    ```

1. Start the server and open http://127.0.0.1:8000/groups?name=Goa%20trip in your browser (`%20` is how a URL writes a space). You get `{"detail":"Method Not Allowed"}`, and the server's terminal shows a new status code: `405 Method Not Allowed`.

### 📖 Theory: methods

The endpoint is there, so why "not allowed"? Every request carries a **method** along with its URL, and the method says what kind of request it is:

- **GET** asks for something and changes nothing. `/health` and `/split` are GETs: ask them a hundred times and nothing on the server changes.
- **POST** creates something new. Making a group changes what the server holds, so it's a POST.

Your browser's address bar only ever sends GET, and this endpoint only answers POST. Hence the 405. To send a POST, use the `/docs` page.

### ⌨️ Activity: create the Goa trip

1. Open http://127.0.0.1:8000/docs and open `POST /groups`. Click **Try it out**, type `Goa trip` in the `name` box, and click **Execute**. Under **Server response** you get `{"id": 1, "name": "Goa trip"}`.

> **Arjun:** It works! But peek at your server's terminal. Every request gets a line there, URL and all.

1. Look at the line for your request: `"POST /groups?name=Goa%20trip HTTP/1.1" 200 OK`. The group's name is sitting in the URL.

> **Kabir:** Later we'll add who's in each group, and expenses with amounts and who paid. All of that in the URL? 😵
>
> **Arjun:** Exactly why it's not how it's done. Here's one expense as a query string:
>
> `POST /expenses?group=1&amount=4000&paid_by=Arjun&shared_by=Arjun,Priya,Kabir&note=Scooters%20and%20fuel`
>
> And URLs get written to logs like that one, for anyone reading the logs to see. A query string is fine for asking a question, like `/split`. Data that *creates* something goes in the request body.

### 📖 Theory: the request body

Besides a method and a URL, a request can carry a **body**: the data itself, sent separately from the URL, usually as **JSON**. That's the format your endpoints have been answering in all along: it looks like a Python dictionary, with text always in double quotes. That expense, as a body:

```json
{"amount": 4000, "paid_by": "Arjun", "shared_by": ["Arjun", "Priya", "Kabir"], "note": "Scooters and fuel"}
```

To tell FastAPI what the body should look like, you describe its shape with **pydantic**. FastAPI uses pydantic behind the scenes for all its input checks, including the 422s in step 4.

```python
from pydantic import BaseModel


class NewGroup(BaseModel):
    name: str
```

You don't need to know classes for this course: read it as "a NewGroup has a `name`, which is text". When a function takes `group: NewGroup`, FastAPI reads the body, checks it against that shape, and hands it to your function as `group`. To get the name, write `group.name`, with a dot. (A dictionary would be `group["name"]`, but a pydantic shape uses dots.) The `(BaseModel)` after the name is what makes `NewGroup` a pydantic shape.

### ⌨️ Activity: send the name in the body

1. Add `from pydantic import BaseModel` with your other imports, and the `NewGroup` class just above `groups = {}`.

1. Change `create_group()` to take the body instead of the query parameter:

    ```python
    @app.post("/groups")
    def create_group(group: NewGroup):
        """Creates a group, like "Goa trip"."""
        group_id = len(groups) + 1
        groups[group_id] = {"id": group_id, "name": group.name}
        return groups[group_id]
    ```

1. Saving restarts the app, and `groups` starts empty again. Refresh `/docs` and open `POST /groups`. The `name` box is gone, and there's a **Request body** box instead. Scroll to **Schemas** at the bottom of the page: there's `NewGroup`, next to two shapes FastAPI adds itself for its error answers.

1. Click **Try it out**, replace the example body with `{}` and click **Execute**. You get `422`, with `"msg": "Field required"` for `name`. The inputs were wrong, in the body this time, and pydantic refused them before `create_group()` ran.

1. Now send `{"name": "Goa trip"}`, then `{"name": "Flat 4B"}`. You get groups 1 and 2. The terminal lines are just `"POST /groups HTTP/1.1" 200 OK`: no names in the URL.

For one field, pydantic may look like a lot. It pays off as inputs grow: an expense will have an amount, who paid and who shares it, and pydantic checks every field, and anything nested inside, before your code runs. The shape is also the **API's contract**: a written-down promise of what the server accepts. `/docs` shows it under **Schemas**, for anyone who builds against it, like Meera's phone app one day.

### ⌨️ Activity: say "created"

One last thing before the group is really done. Creating a group answers `200`, the same code `/split` gets, though `/split` creates nothing. The convention for "it worked, and something new exists now" is **201 Created**, so Meera's phone app could show "Group created! 🎉" from the code alone. The decorator takes a `status_code=` to set it.

1. Make `POST /groups` answer `201`: add `status_code=201` inside the decorator's brackets, after the path.

1. Refresh `/docs`. Under `POST /groups`, **Responses** now lists `201` instead of `200`. Create the Goa trip again (saving emptied `groups`): the code is `201`.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests.

    ```bash
    python -m pytest tests/test_step_05_app.py tests/test_step_05_why.py
    ```

    All the tests pass.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Create trip groups from a request body, answering 201"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 6.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`NameError: name 'BaseModel' is not defined`:** the pydantic import is missing at the top of `app/main.py`.
- **`/docs` still shows a `name` box:** refresh the page after saving.
- **`/docs` won't send your body, or shows an error:** check it's valid JSON, with double quotes: `{"name": "Goa trip"}`.
- **Setting the code:** the decorator becomes `@app.post("/groups", status_code=201)`. The code is a plain number, not text.
- **Group ids keep restarting at 1:** that's expected. Each save restarts the app and empties `groups`.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%205%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
