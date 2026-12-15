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

Time to set the project up on *your* laptop and find out who's right this time.

### 📖 Theory: virtual environments and pinned packages

Python installs packages into a folder called `site-packages`. Without a virtual environment, every project on your machine shares one. Install something once for any project, and every other project quietly "has" it too.

A **virtual environment** (`.venv`) is a private package folder for one project. When you *activate* it, `python` and `pip` in that terminal point inside `.venv`, and only what this project lists is there.

`requirements.txt` is that list. An exact pin like `fastapi==0.168.1` means everyone (you, Priya, and the checker that grades your work) installs the same thing. If a package is on someone's machine but missing from this file, it works for them and breaks for everyone else.

### ⌨️ Activity: set it up, find the bug, fix it for everyone

1. Clone **your copy** to your laptop. On your copy's page, click the green **Code** button and copy the HTTPS URL.

    ```bash
    git clone https://github.com/<your-username>/<your-copy>.git
    cd <your-copy>
    ```

1. Your work from step 1 is on the `trip-app` branch. Switch to it, and stay on it for the rest of the course.

    ```bash
    git switch trip-app
    ```

1. Open `SETUP.md` and follow Arjun's notes. When you run the tests, read the error carefully. Priya was right.

1. Work out why it works for Arjun and not for you. The error names a missing package. Your `.venv` only has what `requirements.txt` lists, and Arjun had installed it on his machine long ago, outside any venv.

1. Fix it for everyone. Install the missing package in your `.venv`, then add it to `requirements.txt` with its exact version. Run the setup tests again until they pass.

1. Run `git status`. Git wants to commit `.venv`, with thousands of files. Add `.venv` to `.gitignore` so it doesn't. Your `.venv` was built for your machine (your paths, your OS), so it's useless anywhere else. `requirements.txt` is what you share, and everyone builds their own `.venv` from it.

1. Commit and push.

    ```bash
    git add -A
    git commit -m "Pin httpx2 and ignore .venv"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 3.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **`git switch trip-app` fails:** run `git fetch` first, then try again.
- **Finding the exact version:** `pip freeze | grep httpx2` (Windows: `pip freeze | findstr httpx2`).
- **`.venv` already got committed:** run `git rm -r --cached .venv`, then commit again.
- **Pushed but nothing happened:** check `git branch` shows `* trip-app`, not `main`.

</details>
