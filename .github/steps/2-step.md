## Step 2: Join the project

<!-- Kind of why (for authors): Under the hood: what a virtual environment isolates, and why "works on my machine" happens -->

You were right: ₹1,300, and a beach-shack dinner that somehow got paid for twice.

> **Kabir:** Okay, okay, I'll delete my copy 😅
>
> **Arjun:** Told you! So, no more spreadsheets? I actually started the app before the trip. The setup notes are in `SETUP.md`, and it all runs fine on my laptop.
>
> **Priya:** Umm… I followed those notes last night and the tests crashed 😕
>
> **Arjun:** Really? It works perfectly for me! Can you take a look when you get a chance?

Time to set the project up on *your* laptop and see for yourself.

### ⌨️ Activity: get the project on your laptop

> [!TIP]
> **Recommended editor:** [VS Code](https://code.visualstudio.com/download) with the [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python). It's not required, but it shows the active virtual environment, runs the terminal for you, and is what most hints in this course assume. You'll also need [Git](https://git-scm.com/downloads) and [Python 3.12 or newer](https://www.python.org/downloads/).

1. Open the repository you created from the template when you started the course. Its address is `https://github.com/<your-username>/<repo-name>`, and it's the same repository this issue is in. Click the green **Code** button there and copy the HTTPS URL, then clone it.

    ```bash
    git clone https://github.com/<your-username>/<repo-name>.git
    cd <repo-name>
    ```

1. Your work from step 1 is on the `trip-app` branch. Switch to it, and stay on it for the rest of the course.

    ```bash
    git switch trip-app
    ```

1. Open `SETUP.md` and follow Arjun's notes, all the way to running the tests. Read the error carefully.

> [!TIP]
> **Did the tests pass for you?** Look at your terminal prompt. If it doesn't start with `(.venv)`, you're running Python outside the virtual environment, just like Arjun. Activate it and run the tests again.

> **Priya:** See? Same crash for me.
>
> **Arjun:** But I've never even seen that error… 🤔

### 📖 Theory: why it works on Arjun's laptop

Python installs packages into a folder called `site-packages`. Without a virtual environment, every project on a machine shares one. Install something once, for anything, and every project on that machine quietly "has" it.

A **virtual environment** (`.venv`) is a private package folder for one project. When it's *activated*, `python` and `pip` point inside `.venv`, and only the packages this project asks for are there. Nothing from the rest of the machine leaks in.

`requirements.txt` is the list of what this project asks for. Arjun installed the test client's package years ago, outside any venv, so his tests always found it. It never made it into `requirements.txt`, so a clean `.venv`, like yours or Priya's, doesn't have it. That's where "works on my machine" comes from.

An exact pin like `fastapi==0.168.1` makes sure everyone, including the checker that grades your work, installs exactly the same thing.

### ⌨️ Activity: fix it for everyone

1. The error tells you which package is missing. Install it inside your activated `.venv`.

1. Fixing it on your laptop only helps you. Add the package to `requirements.txt` with its exact version, so everyone else gets it too.

1. Run the setup tests again. They should pass now.

> **Arjun:** Oh no. I installed that ages ago for a different project 🙈 Thanks for adding it to the list!

### ⌨️ Activity: save your work

1. Check what git sees before you commit.

    ```bash
    git status
    ```

    Surprised by what it shows? Read the next part before committing anything.

### 📖 Theory: what doesn't belong in git

`git status` lists `.venv`, which has thousands of files inside. Your `.venv` was built for your machine: your folder paths, your operating system, your Python. Copied anywhere else, it's useless.

What you share is the *recipe*, `requirements.txt`, and everyone builds their own `.venv` from it. A `.gitignore` file tells git which files to leave alone.

### ⌨️ Activity: ignore it, then push

1. Add `.venv` on its own line in `.gitignore`. Run `git status` again: `.venv` is gone, and only your real changes are left.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Pin httpx2 and ignore .venv"
    git push
    ```

1. Come back to this issue. Mona checks your work in about 20 seconds and posts step 3.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`git switch trip-app` fails:** run `git fetch` first, then try again.
- **Finding the exact version:** `pip freeze | grep httpx2` (Windows: `pip freeze | findstr httpx2`).
- **`.venv` already got committed:** run `git rm -r --cached .venv`, then commit again.
- **Pushed but nothing happened:** check that `git branch` shows `* trip-app`, not `main`.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%202%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
