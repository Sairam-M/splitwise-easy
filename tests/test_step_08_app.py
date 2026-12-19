"""Step 8: your own tests pass, and names are tidied before they're compared."""

import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app

ROOT = Path(__file__).resolve().parent.parent
YOUR_TESTS = ROOT / "tests" / "test_members.py"

client = TestClient(app)


def run_your_tests(bug=None):
    env = {"BUG": bug} if bug else {}
    import os

    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "tests.bugs_for_step_08", str(YOUR_TESTS)],
        cwd=ROOT,
        env={**os.environ, **env},
        capture_output=True,
        text=True,
    )
    return result.returncode, result.stdout


def test_you_wrote_tests():
    assert YOUR_TESTS.exists(), "There's no tests/test_members.py yet. Your tests go in that file."
    how_many = YOUR_TESTS.read_text(encoding="utf-8").count("def test_")
    assert how_many >= 5, (
        "tests/test_members.py should have at least 5 tests: adding a member, and one for each of bugs #1 to #4."
    )


def test_your_tests_pass_on_your_app():
    code, output = run_your_tests()
    assert code == 0, "Your own tests fail on your app. Run python -m pytest tests/test_members.py:\n" + output[-1500:]


def test_names_are_tidied():
    group_id = client.post("/groups", json={"name": "Goa trip"}).json()["id"]
    added = client.post(f"/groups/{group_id}/members", json={"name": " Priya "})
    assert added.status_code == 201
    assert added.json()["members"] == ["Priya"], (
        f'Adding " Priya " stored {added.json()["members"]}. Store the name without the extra spaces.'
    )
    messy_first = client.post("/groups", json={"name": "Pondicherry"}).json()["id"]
    stored = client.post(f"/groups/{messy_first}/members", json={"name": " arjun"}).json()["members"]
    assert stored == ["Arjun"], f'Adding " arjun" stored {stored}. Store the tidy name: "Arjun".'
    for twin in [" Priya", "PRIYA", "priya "]:
        response = client.post(f"/groups/{group_id}/members", json={"name": twin})
        assert response.status_code == 409, f'Adding "{twin}" after Priya answered {response.status_code}, not 409.'
