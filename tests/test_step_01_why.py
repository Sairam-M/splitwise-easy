"""Step 1 why (under the hood): a virtual environment belongs to one machine."""

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_venv_is_ignored_by_git():
    lines = [l.strip().rstrip("/") for l in (ROOT / ".gitignore").read_text().splitlines()]
    assert ".venv" in lines, (
        "Add .venv to .gitignore. It holds paths and binaries built for your machine, "
        "so it won't work on anyone else's. requirements.txt is what you share."
    )


def test_venv_is_not_committed():
    tracked = subprocess.run(
        ["git", "ls-files", ".venv"], cwd=ROOT, capture_output=True, text=True
    ).stdout.strip()
    assert tracked == "", (
        ".venv is committed. Remove it from git with `git rm -r --cached .venv`, "
        "then commit again."
    )
