# Setup notes

Hey! Arjun here. This is how I run the app. Takes about five minutes.

## 1. Make a virtual environment

From the project folder:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
```

Your prompt should now start with `(.venv)`. Activate it again every time you open a new terminal.

## 2. Install the packages

```bash
pip install -r requirements.txt
```

## 3. Check it works

```bash
python -m pytest tests/test_setup.py
```

You should see `1 passed`. That's it, you're set up. 🎉
