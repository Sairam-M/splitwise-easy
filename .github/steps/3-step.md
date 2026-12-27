## Step 3: Meet the API

<!-- Kind of why (for authors): Under the hood: what a server is, how a request reaches a function, and that the docs page is generated from the code -->

The project runs on your laptop now. Over in the group chat, Arjun has gone quiet, and the questions keep coming.

> **Rohan:** Arjun, what was my share of the villa again?
>
> **Meera:** And the parasailing? 🪂
>
> **Arjun:** On a call for the next hour 🙈 You've got the project now, can you run my splitter for them? `python -m scripts.split AMOUNT PEOPLE`

### ⌨️ Activity: run Arjun's script

1. In your project folder, with `.venv` active and on `trip-app`, work out Rohan's villa share (₹30,000 between 5).

    ```bash
    python -m scripts.split 30000 5
    ```

1. Now Meera's parasailing (₹3,600 between 3).

    ```bash
    python -m scripts.split 3600 3
    ```

It works, but every answer had to go through someone with the project set up.

> **Rohan:** ₹6,000, got it 🙏
>
> **Meera:** ₹1,200 for parasailing, thanks! But okay, real talk. I'm not a developer 🙈 I can't do venvs and scripts every time I want to know what I owe. Can't we just have an *app*?
>
> **Arjun:** Back! That's the plan. The script is a stopgap. The app is the start of something you can all use.
>
> **Priya:** Then before we help build it, walk us through what you've set up so far. What's actually in there?
>
> **Arjun:** Easiest way is to run it. Start it up and I'll explain as you go 👇

### ⌨️ Activity: start it up

1. In your project folder, with `.venv` active and on `trip-app`, start the app.

    ```bash
    uvicorn app.main:app --reload
    ```

> **Priya:** It's just… sitting there. Did it hang?
>
> **Arjun:** Nope! That's **uvicorn**, a *server*. Unlike a script, it doesn't do one job and quit. It starts, then waits for requests, for as long as it's running. Open `/health` in your browser.

1. Open http://127.0.0.1:8000/health. You get back `{}`.

1. Now look at the terminal where uvicorn is running. A new line appeared, something like `"GET /health HTTP/1.1" 200 OK`. That's your request arriving at the server.

### ⌨️ Activity: poke at it

1. Ask the same thing two more ways, and watch a new line appear in the server's terminal each time:
    - Open http://127.0.0.1:8000/docs, a page FastAPI builds for every app. Open `GET /health`, click **Try it out**, then **Execute**.
    - Open a *second* terminal (the first is busy running the server) and use `curl`, a small program that sends a request from the command line:

        ```bash
        curl http://127.0.0.1:8000/health
        ```

> **Meera:** So the browser, that docs page and the terminal all just… ask the same URL?
>
> **Arjun:** Exactly. A request is just a URL sent to the server, and any program can send one. One day it'll be an app on your phone.

1. Stop the server with `Ctrl+C`, then refresh `/health` in the browser. It can't connect. Start uvicorn again and refresh: it's back.

> **Meera:** So it only works while that thing is running?
>
> **Arjun:** Yep. No running server, no answer.

1. Try a path nobody has written yet: http://127.0.0.1:8000/hello. You get `{"detail":"Not Found"}`.

> **Priya:** So where do the URLs that *do* work come from?
>
> **Arjun:** From the code. Open `app/main.py`.

### ⌨️ Activity: find the URL in the code

`app/main.py` is short. `app = FastAPI(...)` creates the app: **FastAPI** is the framework that turns ordinary Python functions into things the server can answer. That's what `app.main:app` in your uvicorn command points to.

Above `def health():` there's `@app.get("/health")`. In Python, a line like this is called a **decorator**. Here it tells FastAPI which URL this function answers. Whatever the function returns is sent back as JSON. A URL plus the function behind it is called an **endpoint**.

1. Change `"/health"` in that line to `"/ping"` and save. Open `/health`: it's not found now. Open `/ping`: it answers. You didn't restart anything, because `--reload` restarts the app whenever you save.

1. Change it back to `"/health"`.

### ⌨️ Activity: make it say something

1. Make `health()` return `{"status": "ok", "app": "splitwise"}`, then refresh `/health`.

> **Meera:** "ok"… but what's this /health thing even *for*? 🤔
>
> **Arjun:** Real apps get checked by monitoring tools every few seconds: "are you alive?" If it stops answering, someone gets alerted. Hmm, the docs page doesn't say any of that, though.

1. Add a one-line docstring as the first line inside `health()`. For example: `"""Says the server is up. Monitoring tools call this every few seconds."""`

1. Refresh `/docs` and open `GET /health`. Your sentence is there. Nobody writes that page by hand: FastAPI builds it from your code (each URL, each function, each docstring), so it never falls out of date.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C`. Then run this step's tests.

    ```bash
    python -m pytest tests/test_step_03_app.py tests/test_step_03_why.py
    ```

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Health check says ok, and explains itself"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 4.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`uvicorn: command not found`:** your `.venv` isn't active in this terminal.
- **`curl` isn't found (older Windows):** use `curl.exe` in PowerShell, or skip it. The docs page and browser do the same thing.
- **Address already in use:** another uvicorn is still running. Stop it with `Ctrl+C` in its terminal.
- **The docstring doesn't show:** it must be the very first line inside the function, in triple quotes.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%203%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
