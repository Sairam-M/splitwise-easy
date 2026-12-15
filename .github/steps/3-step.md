## Step 3: From script to server

<!-- Kind of why (for authors): Under the hood: a script runs once and forgets; a server keeps running and remembers between requests (until it restarts) -->

The project runs on your laptop now. Meanwhile, the group chat hasn't stopped.

> **Rohan:** Arjun, what was my share of the villa again?
>
> **Meera:** And the parasailing? 🪂
>
> **Kabir:** Same question as Rohan, but for the beach-shack dinner 🙏
>
> **Arjun:** One at a time please 😅 Running my script for each of you…

Arjun has a little script that splits a bill. Try it the way he does.

### ⌨️ Activity: run Arjun's script

1. Open a terminal in the project folder and activate your `.venv`. Make sure you're on `trip-app`.

1. Run Arjun's script for the villa, then for the parasailing, then once more for the dinner.

    ```bash
    python -m scripts.split 30000 5
    python -m scripts.split 3600 3
    python -m scripts.split 6000 5
    ```

1. Look at the first words of each line. Arjun's script counts its splits, but it says `Split #1` every single time.

> **Meera:** Can't I just check it myself? From my phone, whenever I want, without waking Arjun up?
>
> **Arjun:** That's literally what the app is for. It just needs to actually be running.

### ⌨️ Activity: start the server

1. Start the app.

    ```bash
    uvicorn app.main:app --reload
    ```

    Notice that your terminal doesn't come back. The command didn't finish, and it isn't stuck either.

1. Open http://127.0.0.1:8000/docs in your browser. This is the app's built-in docs page. Open `GET /health`, click **Try it out**, then **Execute**. It answers `{}`.

### 📖 Theory: what a server does differently

A **script** starts, does its job and exits. Anything it kept in variables, like Arjun's `splits_done`, disappears when it ends. The next run starts from zero, which is why it always said `Split #1`. And it only runs when someone at that computer types the command.

A **server** starts once and then *waits*. That's why your terminal didn't come back: uvicorn is listening for requests. Anyone who can reach it (your browser now, Meera's phone one day) can ask it something at any time. Because it keeps running, whatever it holds in memory survives from one request to the next.

Each URL the server answers is an **endpoint**: a normal Python function that FastAPI calls when a request arrives for that path. Whatever the function returns is sent back as JSON.

`/health` is a real-world habit. Hosting platforms and monitoring tools call it every few seconds just to ask "are you alive?", so it should answer quickly and plainly.

### ⌨️ Activity: make the server useful

Open `app/main.py`. It has three small `TODO`s.

1. Make `/health` say it's alive: `{"status": "ok", "app": "splitwise", "splits_done": ...}`. Save the file. `--reload` restarts the server for you, so just run it again in `/docs`.

1. Add `GET /split`, which takes `amount` and `people` from the URL (`/split?amount=30000&people=5`) and returns `{"share": ...}`. Use Arjun's `share()` from `app/splitting.py` rather than writing the maths again. It's the same logic, just reached a different way.

1. Make every call to `/split` add one to a count kept *outside* the function, and show that count in `/health`.

1. In `/docs`, split a few bills, then check `/health`. The count goes up with every request: the server remembers what the script forgot.

1. Stop the server with `Ctrl+C`, start it again, and check `/health` once more.

> **Arjun:** Wait, it's back to zero? 😬
>
> **Priya:** So it remembers… until it restarts. Our expenses had better not live there.

They won't for long. That's a problem for a later step.

### ⌨️ Activity: check and push

1. Run this step's tests.

    ```bash
    python -m pytest tests/test_step_03_app.py tests/test_step_03_why.py
    ```

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Health check and split endpoint"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 4.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`uvicorn: command not found`:** your `.venv` isn't active in this terminal.
- **Reading values from the URL:** add them as function parameters with types, like `def split(amount: float, people: int):`. FastAPI fills them from `?amount=...&people=...`. See [Query parameters](https://fastapi.tiangolo.com/tutorial/query-params/) in the FastAPI docs.
- **The count is always 1, or Python complains about it:** create it at the top of the file, outside any function. Inside the function, write `global splits_done` before you change it.

</details>
