## Step 1: Get the app running

Five friends are back from Goa. The trip spreadsheet has three versions, two formulas that disagree, and one very upset Arjun. You're going to build a small app that keeps the trip's money straight.

Before writing any features, you need the project to run on your machine, the same way it runs for everyone else.

**Kind of "why" in this step:** under the hood. You'll see what a virtual environment actually isolates, and why it never goes into git.

### 📖 Theory: virtual environments and pinned packages

Python installs packages into a folder called `site-packages`. Without a virtual environment, every project on your machine shares one folder. Project A needs `fastapi` 0.100 and project B needs 0.168, and one of them breaks.

A **virtual environment** (`.venv`) is a private copy of that folder for this project. When you *activate* it, `python` and `pip` in that terminal point inside `.venv`. Open a new terminal without activating it, and you're back to the system Python, which knows nothing about what you installed.

`requirements.txt` is the list of packages this project needs. An exact pin such as `fastapi==0.168.1` means everyone, including the checker that grades your work, installs the same version. "Works on my machine" usually starts with a missing or unpinned line here.

> [!NOTE]
> The checker installs **only** what's in `requirements.txt`. If a package is on your machine but not in that file, your tests pass locally and fail here.

### ⌨️ Activity: run it, fix it, pin it

1. Clone your copy of this repository, and create a branch for your work. Every step is checked when you push to this branch.

    ```bash
    git checkout -b trip-app
    ```

1. Create and activate a virtual environment, then install the requirements.

    ```bash
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    ```

1. Start the API and open http://127.0.0.1:8000/docs in your browser. Try `GET /health`.

    ```bash
    uvicorn app.main:app --reload
    ```

1. Run the step 1 tests. Read the error before fixing anything.

    ```bash
    python -m pytest tests/test_step_01_app.py
    ```

1. The tests use FastAPI's `TestClient`, which needs a package called `httpx`. Install it, and add it to `requirements.txt` with its exact version.

1. Open `app/main.py` and finish the `TODO` so `/health` returns `{"status": "ok", "app": "splitwise"}`.

1. Run `git status`. Notice that git wants to commit `.venv`, with thousands of files. Add `.venv` to `.gitignore` so it doesn't. Your `.venv` was built for your machine (your paths, your OS), so it's useless anywhere else. `requirements.txt` is what you share, and everyone builds their own `.venv` from it.

1. Run all step 1 tests, then commit and push.

    ```bash
    python -m pytest tests/test_step_01_app.py tests/test_step_01_why.py
    git add -A && git commit -m "Step 1: app runs" && git push -u origin trip-app
    ```

1. Wait about 20 seconds and refresh this issue. Mona will check your work and post step 2.

<details>
<summary>Having trouble? 🤷</summary><br/>

- `ModuleNotFoundError: No module named 'httpx'`: that's expected, and it's step 5 of this activity.
- `pip freeze | grep httpx` (Windows: `pip freeze | findstr httpx`) shows the exact version to pin.
- `uvicorn: command not found` usually means `.venv` isn't activated in this terminal.
- `.venv` already got committed? Run `git rm -r --cached .venv`, then commit again.
- Pushed but nothing happened? Make sure you pushed to `trip-app`, not `main`.

</details>
