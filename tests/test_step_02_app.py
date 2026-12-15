"""Step 2: the project installs and runs from requirements.txt alone."""

import re
from pathlib import Path

REQUIREMENTS = Path(__file__).resolve().parent.parent / "requirements.txt"


def test_test_client_package_is_pinned():
    text = REQUIREMENTS.read_text()
    assert re.search(r"^httpx2==\d", text, re.MULTILINE), (
        "Add httpx2 to requirements.txt with an exact version, like httpx2==2.18.1. "
        "Tip: `pip freeze | grep httpx2` shows the version you installed."
    )


def test_api_starts_from_requirements_alone():
    from tests.test_setup import test_api_starts_and_serves_docs

    test_api_starts_and_serves_docs()
