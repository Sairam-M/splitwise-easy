## Step 3: Meet the API

<!-- Kind of why (for authors): Under the hood: what uvicorn and FastAPI do with a request, and that the docs page is generated from your code -->

The project runs on your laptop now. Meanwhile, the group chat hasn't stopped.

> **Rohan:** Arjun, what was my share of the villa again?
>
> **Meera:** And the parasailing? 🪂
>
> **Kabir:** Same question as Rohan, but for the beach-shack dinner 🙏
>
> **Arjun:** One at a time please 😅 Running my script for each of you…

### ⌨️ Activity: run Arjun's script

1. In your project folder, with `.venv` active and on `trip-app`, run Arjun's script for the villa.

    ```bash
    python -m scripts.split 30000 5
    ```

It works, but only on Arjun's laptop, and only when Arjun is there to run it.

> **Meera:** Can't I just check it myself? From my phone, whenever I want, without waking Arjun up?
>
> **Arjun:** That's literally what the app is for. It can't do much yet, but it runs. Try it!

### ⌨️ Activity: start the server

1. Start the app.

    ```bash
    uvicorn app.main:app --reload
    ```

    Your terminal doesn't come back. The command hasn't finished, and it isn't stuck either.

1. Open http://127.0.0.1:8000/health in your browser. You get back `{}`.

### 📖 Theory: what just started

**uvicorn** is a *server*: a program that starts once, then keeps running and waits. It listens at an address (`127.0.0.1:8000` means "this computer, door number 8000"). Each time a request arrives, it hands the request to your app and sends the answer back. That's why your terminal didn't come back: uvicorn is waiting for the next request.

That's the difference from Arjun's script. A script runs when someone types the command, does one job and exits. A server is always there, so anyone who can reach it can ask it something at any time. Today that's your browser. One day it could be Meera's phone.

### ⌨️ Activity: ask it three ways

The same request, from three places:

1. **The browser's address bar:** you just did this with `/health`.

1. **The docs page:** open http://127.0.0.1:8000/docs. FastAPI builds this page for every app. Open `GET /health`, click **Try it out**, then **Execute**.

1. **The terminal:** open a *second* terminal (the first one is busy running the server) and use `curl`, a small program that sends a request from the command line.

    ```bash
    curl http://127.0.0.1:8000/health
    ```

All three get the same `{}`. A request is just a URL sent to the server, and any program can send one.

### 📖 Theory: reading `app/main.py`

Open `app/main.py`. It's short:

- `app = FastAPI(...)` creates the app. **FastAPI** is the framework that turns ordinary Python functions into things a server can answer. `app.main:app` in your uvicorn command means "the `app` object inside `app/main.py`".
- `@app.get("/health")` is the line above the function. In Python this is called a **decorator**. Here it tells FastAPI: "when a request comes in for `/health`, call this function." (`get` is the kind of request; there's more on that in the next step.)
- `def health():` is a normal function. Whatever it returns, FastAPI sends back as JSON. Right now that's `{}`.

A path plus the function that answers it is called an **endpoint**.

### ⌨️ Activity: make it say something

1. Change `health()` to return `{"status": "ok", "app": "splitwise"}`. Save the file.

1. Refresh http://127.0.0.1:8000/health. You don't need to restart anything: `--reload` noticed the change and restarted the app for you.

> **Priya:** Okay, it says ok. But what *is* /health for? The docs page doesn't say anything about it 🤔

1. Add a one-line docstring as the first line inside `health()`, explaining what it's for. For example: `"""Says the server is up. Monitoring tools call this every few seconds."""`

1. Refresh `/docs` and open `GET /health`. Your sentence is there.

### 📖 Theory: the docs page is built from your code

Nobody wrote the docs page by hand. FastAPI reads your code (each decorator's path, each function's name and docstring) and builds `/docs` from it. Change the code and the docs change with it, so they never drift out of date.

As for what `/health` is for: in real systems, hosting platforms and monitoring tools call it every few seconds just to ask "are you alive?". If it stops answering, someone gets alerted.

### ⌨️ Activity: check and push

1. Stop the server with `Ctrl+C` in its terminal. Then run this step's tests.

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
