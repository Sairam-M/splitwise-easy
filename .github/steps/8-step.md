## Step 8: Write tests that catch bugs

<!-- Kind of why (for authors): Explain it back: a test is only worth having if it fails when the bug comes back -->

Meera signed off on the group, and Arjun's still hunting for time for expenses 🤞 Then, in the group chat:

> **Rohan:** Confession: I've been doing a Python course at night 🤓 I read your `add_member()` and wrote a shorter version. Can you drop it in?
>
> **Rohan:** I checked it myself, too:
> 1. Add the five to a group: `201` each.
> 2. Add Arjun again: `409`.
> 3. Open `/groups/0`: `Group not found`.

Here's Rohan's version. It looks the group up once, and reuses it:

```python
@app.post("/groups/{group_id}/members", status_code=201)
def add_member(group_id: int, member: NewMember):
    """Adds one person to a group."""
    group = groups[group_id]
    if member.name in group["members"]:
        raise HTTPException(status_code=409, detail=f"{member.name} is already in this group")
    group["members"].append(member.name)
    return group
```

### ⌨️ Activity: bring in Rohan's version

1. Replace your whole `add_member()` with Rohan's.

1. Start the server, and run Rohan's three checks in `/docs` and your browser: create the Goa trip, add the five friends, add Arjun again, and open http://127.0.0.1:8000/groups/0. You get `201` five times, then `409`, then `{"detail":"Group not found"}`. Everything Rohan listed still works.

Then:

> **Kabir:** 🐞 **Bug report #3**
> **Try:** add Meera to group `0`.
> **Expected:** `404`, `Group not found`, like before.
> **I bet you get:** a crash. Rohan checked *opening* group 0. Nobody checked *adding* to it 😏

1. In `/docs`, add `{"name": "Meera"}` to group `0`. You get `500 Internal Server Error`, and the terminal ends in `KeyError: 0`. In step 7 that answered `404`. Rohan's shorter version dropped the check, and bug #2 is half back.

> **Rohan:** Oh no. I only tested the three things I remembered 🙈
>
> **Arjun:** That's not a Rohan problem, that's a people problem. Nobody remembers every check, every time.

Before reading on, think about it: how would *you* make sure a bug that's been fixed stays fixed, whoever changes the code next?

Checking by hand means redoing every bug report Kabir ever filed after every change, and reading every answer. Two reports today, thirty by the end of the trip. Rohan checked three things and missed the fourth. Everyone would, sooner or later.

> **Arjun:** So don't remember. Write each check down once, as code, and let the computer run all of them every time. That's a **test**. You've been running Mona's tests since step 2. Now you write your own.

1. Fix Rohan's version first: put your `404` check back at the start of `add_member()`, before `group = groups[group_id]`. Adding Meera to group `0` answers `404` again.

### 📖 Theory: what a test is

A **test** is a function whose name starts with `test_`. It does what you'd do by hand, sends requests and reads the answers, then checks the answers with `assert`. `assert` is plain Python: `assert response.status_code == 201` does nothing if it's true, and stops the test with a failure if it's false.

**pytest** finds every `test_` function in files named `test_*.py`, runs them, and reports which failed and why.

To send requests, tests use FastAPI's **`TestClient`**. It needs `httpx2`, the package you added to `requirements.txt` in step 2. It talks to your app directly, so no server needs to be running, and it works like the browser or `/docs`:

```python
response = client.post("/groups", json={"name": "Goa trip"})
response.status_code   # 201
response.json()        # {"id": 1, "name": "Goa trip", "members": []}
```

### ⌨️ Activity: write your first test

1. Create a new file, `tests/test_members.py`, and start it with this. The test does Rohan's check number 2: make a group, add Arjun twice, and check the second answer.

    ```python
    from fastapi.testclient import TestClient

    from app.main import app

    client = TestClient(app)


    def make_goa_trip():
        return client.post("/groups", json={"name": "Goa trip"}).json()["id"]


    def test_same_name_twice_is_409():
        group_id = make_goa_trip()
        client.post(f"/groups/{group_id}/members", json={"name": "Arjun"})
        response = client.post(f"/groups/{group_id}/members", json={"name": "Arjun"})
        assert response.status_code == 409
    ```

    Your app *raises* the `409`, but the test needs no `try` or `except` to catch it. FastAPI turns an `HTTPException` into a normal answer, so the test gets a response like any other and just reads its `status_code`. Only a crash that nothing handled, like the `KeyError` from bug #2, comes out in the test as an error.

    `make_goa_trip()` is a helper, not a test: its name doesn't start with `test_`. It returns the new group's id, and the test uses that id instead of assuming `1`. All your tests share the same running app, so the Goa trip could be group 1 or group 7, depending on which tests ran before it.

1. Run it:

    ```bash
    python -m pytest tests/test_members.py
    ```

    `1 passed`. Each passing test is a dot, so you'll see one `.`.

1. Your turn: add `test_add_a_member()`. Make the Goa trip, add Arjun, and assert the answer is `201` and `"members"` is `["Arjun"]`. `response.json()` gives you the answer's body as a dictionary.

1. And one for bug #2, `test_missing_group_is_404()`. Open a group that doesn't exist, like `/groups/99999`, and assert the answer is `404`.

1. And one for bug #3, the check Rohan missed: `test_adding_to_a_missing_group_is_404()`. Add Meera to group `99999`, and assert `404`.

1. Run them. `4 passed`, in well under a second.

### ⌨️ Activity: make sure they can fail

> **Kabir:** Hang on. How do I know these tests actually check anything? A test that always passes would look exactly the same 🤨

He's right: a test is only worth having if it fails when the bug is there. So bring Rohan's slip back on purpose, and watch.

1. In `add_member()`, put a `#` in front of both the `if` line of your `404` check and its `raise` line, so Python skips them. (Commenting out only the `raise` leaves the `if` with nothing under it, and Python stops with an `IndentationError`.)

1. Run your tests. `test_adding_to_a_missing_group_is_404` fails, with `KeyError: 99999` and the line in your app that crashed. Not a `500`: a crash that nothing handled reaches the test as the error itself. Either way, Rohan's slip is caught.

1. Take both `#`s out again, and run your tests: `4 passed`.

> **Kabir:** Okay, that's a bit scary. It's like having a me that never sleeps 😅
>
> **Rohan:** And next time I send a "shorter version", it runs these first 😅

### ⌨️ Activity: test first, then fix bug #4

This time, write the test *before* the fix. It reproduces the bug in code, so you never have to click through it again.

> **Kabir:** While we're at it. Rohan copy-pastes names from WhatsApp, and they always come with a space in front. And my caps lock is… a lifestyle 😅
>
> **Kabir:** 🐞 **Bug report #4**
> **Try:** add Arjun to a group, then add `" Arjun"` (with a space in front), then `"ARJUN"`.
> **Expected:** the app says Arjun's already there.
> **I bet you get:** three Arjuns.
>
> **Priya:** Three Arjuns means my villa splits seven ways 😑

Your `409` check compares names exactly, and to Python, `"Arjun"`, `" Arjun"` and `"ARJUN"` are three different strings.

1. Your turn: add two tests from Kabir's report. `test_copy_pasted_space_is_the_same_person()` adds `"Arjun"`, then `" Arjun"`, and asserts the second answer is `409`. `test_caps_lock_is_the_same_person()` does the same with `"Kabir"`, then `"KABIR"`.

1. Run your tests. The two new ones fail, with `assert 201 == 409`. That's bug #4, reproduced in code. A failing test before a fix is a good sign: it proves the test can see the bug.

Now the fix. Two string methods help:

- `.strip()` removes spaces from both ends: `" Arjun ".strip()` is `"Arjun"`.
- `.lower()` makes every letter small: `"ARJUN".lower()` is `"arjun"`.

1. In `add_member()`, tidy the name first, and use the tidy name from then on: `name = member.name.strip()`. Store `name`, and use it in the `409` message.

1. Your turn: make the duplicate check ignore capitals. Compare `name.lower()` with a lower-case copy of everyone who's already in the group:

    ```python
    taken = [m.lower() for m in groups[group_id]["members"]]
    ```

    That's a **list comprehension**: a one-line way to build a new list from another. It does the same as this loop:

    ```python
    taken = []
    for m in groups[group_id]["members"]:
        taken.append(m.lower())
    ```

1. Run your tests: `6 passed`. Bug #4 is fixed, and the old bugs are still fixed, all in one command, with no clicking.

> **Arjun:** And that's the whole point. From now on, every bug Kabir finds becomes a test, and it stays found.
>
> **Kabir:** So I find them, and the tests keep them caught. I'll allow it 😎
>
> **Priya:** 11 days 😬 Expenses next?

### ⌨️ Activity: check and push

1. Run this step's tests:

    ```bash
    python -m pytest tests/test_step_08_app.py tests/test_step_08_why.py
    ```

    Mona's check puts each of Kabir's bugs back into the app, one at a time, and runs *your* tests against it. If your tests still pass with a bug back in, the check fails and says which bug slipped through.

1. Commit and push. Your tests go with your code, so they protect everyone who works on it.

    ```bash
    git add -A
    git commit -m "Tests for members, and tidy names"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 9.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`no tests ran`:** the file must be named `test_members.py`, inside `tests/`, and each test's name must start with `test_`.
- **`ModuleNotFoundError: No module named 'app'`:** run pytest from the top folder of the repo, the one with `app/` and `tests/` in it.
- **`KeyError` inside your test:** you probably used a fixed id like `/groups/1/members`. Use the id from `make_goa_trip()`.
- **A check says a bug slipped through:** look at Kabir's report for that bug and make sure one of your tests does exactly that, and asserts the code the app should answer.
- **`409` for a new person:** check that `taken` is built from the group's members, and that you compare `name.lower()`, not `member.name`.
- **The stored name still has spaces:** append `name`, not `member.name`.

</details>
