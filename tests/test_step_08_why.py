"""Step 8 why: a test is only worth having if it fails when the bug comes back.

Each check here puts one of Kabir's old bugs back into the app, runs your tests,
and expects at least one of them to fail.
"""

import pytest

from tests.test_step_08_app import YOUR_TESTS, run_your_tests

BUGS = {
    "second_arjun": "Bug #1 is back (Arjun can be added twice)",
    "missing_group": "Bug #2 is back (opening a missing group crashes with a 500)",
    "rohans_slip": "Bug #3 is back (adding someone to a missing group crashes, like Rohan's shorter version)",
    "untidy_names": 'Bug #4 is back (" Arjun" and "KABIR" count as new people)',
}


@pytest.mark.parametrize("bug", BUGS)
def test_your_tests_catch_the_bug(bug):
    assert YOUR_TESTS.exists(), "There's no tests/test_members.py yet."
    code, output = run_your_tests(bug)
    assert code != 0, (
        f"{BUGS[bug]}, but all your tests still pass, so they wouldn't catch it. "
        "Write a test that does what Kabir's bug report did, and checks the answer the app should give."
    )
