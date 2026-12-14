"""Step 1: the app runs, and its dependencies are pinned."""

import re
from pathlib import Path

REQUIREMENTS = Path(__file__).resolve().parent.parent / "requirements.txt"


def test_httpx_is_pinned_in_requirements():
    text = REQUIREMENTS.read_text()
    assert re.search(r"^httpx==\d", text, re.MULTILINE), (
        "Add httpx to requirements.txt with an exact version, like httpx==0.29.0. "
        "Tip: `pip freeze | grep httpx` shows the version you installed."
    )


def test_health_says_ok():
    from fastapi.testclient import TestClient  # needs httpx installed

    from app.main import app

    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "app": "splitwise"}
