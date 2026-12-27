## Step 8: Write tests that catch bugs

<!-- Kind of why (for authors): Explain it back: a test is only worth having if it fails when the bug comes back -->

Meera signed off on the group, and Arjun's still hunting for time for expenses 🤞 Then, in the group chat:

> **Kabir:** Been thinking about how people will actually type names. Rohan copy-pastes everything from WhatsApp, and it always comes with a space in front. And my caps lock is… a lifestyle 😅
>
> **Kabir:** 🐞 **Bug report #3**
> **Try:** add Arjun to a group, then add `" Arjun"` (with a space in front), then `"ARJUN"`.
> **Expected:** the app says Arjun's already there.
> **I bet you get:** three Arjuns.
>
> **Priya:** Three Arjuns means my villa splits seven ways 😑

### ⌨️ Activity: reproduce and fix bug #3

1. Start the server. In `/docs`, create the Goa trip and add `{"name": "Arjun"}`, then `{"name": " Arjun"}`, then `{"name": "ARJUN"}`. All three answer `201`, and `"members"` is `["Arjun", " Arjun", "ARJUN"]`.

Your `409` check compares names exactly, and to Python, `"Arjun"`, `" Arjun"` and `"ARJUN"` are three different strings. Two string methods help:

- `.strip()` removes spaces from both ends: `" Arjun ".strip()` is `"Arjun"`.
- `.lower()` makes every letter small: `"ARJUN".lower()` is `"arjun"`.

So two names are the same person if they match once both are stripped and lower-cased.

1. Your turn: in `add_member()`, replace the duplicate check with a loop. Go through the group's members, and if any of them, stripped and lower-cased, equals the new name stripped and lower-cased, raise the `409`. Then append the new name with its spaces stripped, so nobody's stored as `" Arjun"`.

1. Saving restarted the app, so create the Goa trip again and add `"Arjun"`, then `" Arjun"`, then `"ARJUN"`. The first answers `201`, and the other two `409`.

### ⌨️ Activity: bring in Rohan's version

The next day:

> **Rohan:** Confession: I've been doing a Python course at night 🤓 I read your `add_member()` and wrote a cleaner version. It tidies the name once, at the top, and stores it neatly too: `" arjun"` becomes `"Arjun"`. Can you drop it in?

Here's Rohan's version:

```python
@app.post("/groups/{group_id}/members", status_code=201)
def add_member(group_id: int, member: NewMember):
    """Adds one person to a group."""
    if group_id not in groups:
        raise HTTPException(status_code=404, detail="Group not found")
    name = member.name.strip().title()
    if name in groups[group_id]["members"]:
        raise HTTPException(status_code=409, detail=f"{name} is already in this group")
    groups[group_id]["members"].append(member.name)
    return groups[group_id]
```

`.title()` capitalises each word: `"arjun".title()` and `"ARJUN".title()` are both `"Arjun"`. If every name is stored in that one shape, the check only needs `in`, with no loop.

1. Replace your whole `add_member()` with Rohan's.

1. Check it the way you checked your own fix. Create the Goa trip, then add `"Arjun"`, `" Arjun"` and `"ARJUN"`: `201`, then `409`, then `409`. Add Arjun once more: `409`. Open `/groups/0`: `Group not found`. Everything you tried still works.

Then:

> **Kabir:** 🐞 **Bug report #4**
> **Try:** a *new* group. Add `" arjun"` first, the way Rohan would paste it. Then add `"Arjun"`.
> **Expected:** `409`, he's already there.
> **I bet you get:** two Arjuns. Everyone tested with `"Arjun"` first. Nobody tried the messy one first 😏

1. Create a second group, `{"name": "Pondicherry"}`. Add `" arjun"`, then `"Arjun"`. Both answer `201`, and `"members"` is `[" arjun", "Arjun"]`. Bug #3 is back.

Look at the last line Rohan wrote: `append(member.name)`. The check uses the tidy `name`, but the *untidy* `member.name` is stored. When `"Arjun"` is stored first, the two happen to match, which is why every check you tried passed. When `" arjun"` comes first, the stored name is untidy, and the tidy `"Arjun"` never matches it.

1. Fix the slip: append `name`, not `member.name`. Saving restarted the app, so create the Pondicherry group again (it's group 1 now), and add `" arjun"`, then `"Arjun"`: `201`, then `409`. The members list is `["Arjun"]`.

> **Rohan:** Oh no. One word 🙈
>
> **Arjun:** And it got past both of you, because the bug only shows up in an order nobody tried. That's not a Rohan problem, that's a people problem.

Before reading on, think about it: how would *you* make sure a fixed bug stays fixed, whoever changes the code next?

Checking by hand means redoing every bug report Kabir has ever filed, in every order that matters, after every change, and reading every answer. Four reports today, thirty by the end of the trip. You'd miss one sooner or later, just as you both missed this one.

> **Arjun:** So don't remember. Write each check down once, as code, and let the computer run all of them every time. That's a **test**. You've been running Mona's tests since step 2. Now you write your own.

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

1. Create a new file, `tests/test_members.py`, and start it with this. The test does bug #1 from step 7: make a group, add Arjun twice, and check the second answer.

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

    Your app *raises* the `409`, but the test needs no `try` or `except` to catch it. FastAPI turns an `HTTPException` into a normal answer, so the test gets a response like any other and just reads its `status_code`. Only a crash that nothing handled, like a `KeyError`, comes out in the test as an error.

    `make_goa_trip()` is a helper, not a test: its name doesn't start with `test_`. It returns the new group's id, and the test uses that id instead of assuming `1`. All your tests share the same running app, so the Goa trip could be group 1 or group 7, depending on which tests ran before it.

1. Run it:

    ```bash
    python -m pytest tests/test_members.py
    ```

    `1 passed`. Each passing test is a dot, so you'll see one `.`.

1. Your turn: add `test_add_a_member()`. Make the Goa trip, add Arjun, and assert the answer is `201` and `"members"` is `["Arjun"]`. `response.json()` gives you the answer's body as a dictionary.

1. And one for bug #2, `test_missing_group_is_404()`. Open a group that doesn't exist, like `/groups/99999`, and assert the answer is `404`.

1. And Kabir's two name reports. `test_messy_names_are_the_same_person()` adds `"Arjun"`, then `" Arjun"` and `"ARJUN"`, and asserts both answer `409`. `test_messy_name_first()` adds `" arjun"` first, then `"Arjun"`, and asserts `409`.

1. Run them. `5 passed`, in well under a second. Every check you clicked through by hand, plus the one nobody tried.

### ⌨️ Activity: make sure they can fail

> **Kabir:** Hang on. How do I know these tests actually check anything? A test that always passes would look exactly the same 🤨

He's right: a test is only worth having if it fails when the bug is there. So put Rohan's slip back on purpose, and watch.

1. In `add_member()`, change the last append back to `append(member.name)`.

1. Run your tests. `test_messy_name_first` fails with `assert 201 == 409`: the answer your app gave, and the one your test expected. Your test caught Rohan's slip in under a second.

1. Change it back to `append(name)`, and run your tests: `5 passed`.

> **Kabir:** Okay, that's a bit scary. It's like having a me that never sleeps 😅
>
> **Rohan:** And next time I send a "cleaner version", I run these first 🫡
>
> **Arjun:** From now on, every bug Kabir finds becomes a test, and it stays found.
>
> **Priya:** 11 days 😬 Expenses next?

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests:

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

- **Your loop for bug #3:** `for m in groups[group_id]["members"]:` then `if m.strip().lower() == member.name.strip().lower():` raise the `409`. After the loop, `append(member.name.strip())`.
- **`no tests ran`:** the file must be named `test_members.py`, inside `tests/`, and each test's name must start with `test_`.
- **`ModuleNotFoundError: No module named 'app'`:** run pytest from the top folder of the repo, the one with `app/` and `tests/` in it.
- **`KeyError` inside your test:** you probably used a fixed id like `/groups/1/members`. Use the id from `make_goa_trip()`.
- **A check says a bug slipped through:** look at Kabir's report for that bug and make sure one of your tests does exactly that, in the same order, and asserts the code the app should answer.
- **The stored name is still messy:** the last line of `add_member()` must append `name`, not `member.name`.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%208%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
