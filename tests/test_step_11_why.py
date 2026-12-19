"""Step 11 why: floats can't hold paise exactly, so money is counted in whole paise, and shares always add up."""

from fastapi.testclient import TestClient

from app.main import app
from tests.test_step_11_app import YOUR_TESTS, goa_with_bill, run_your_tests, shares_of, split_paise

client = TestClient(app)

CASES = [(100000, 3), (10000, 7), (3000000, 5), (1, 3), (1999, 2), (999999, 4)]


def test_shares_are_whole_paise_that_add_up():
    for total, people in CASES:
        shares = split_paise()(total, people)
        assert len(shares) == people, f"split_paise({total}, {people}) gave {len(shares)} shares, not {people}."
        assert all(type(s) is int for s in shares), (
            f"split_paise({total}, {people}) gave {shares}. Every share should be a whole number of paise (an int). "
            "Use // and %, not /."
        )
        assert sum(shares) == total, f"split_paise({total}, {people}) gave {shares}, which adds up to {sum(shares)}."
        assert max(shares) - min(shares) <= 1, f"split_paise({total}, {people}) gave {shares}. That's not fair."


def test_a_bill_with_paise_adds_up():
    group_id, expense_id = goa_with_bill(amount=19.99, shared_by=["Arjun", "Kabir"])
    shares = shares_of(group_id, expense_id)
    assert shares == {"Arjun": 10.0, "Kabir": 9.99}, (
        f"A ₹19.99 bill between two gave {shares}. Expected Arjun 10.0 and Kabir 9.99. "
        "If you used int(amount * 100), try round(): 19.99 * 100 is 1998.9999999999998, and int() just chops."
    )


def test_shares_follow_a_fixed_bill():
    group_id, expense_id = goa_with_bill()
    shares_of(group_id, expense_id)
    client.patch(f"/groups/{group_id}/expenses/{expense_id}", json={"amount": 1500})
    shares = shares_of(group_id, expense_id)
    assert shares == {"Arjun": 500.0, "Kabir": 500.0, "Rohan": 500.0}, (
        f"After fixing the bill to ₹1,500, the shares are {shares}. Work them out from the bill each time, don't store them."
    )


def test_a_missing_bill_is_404():
    group_id, expense_id = goa_with_bill()
    shares_of(group_id, expense_id)
    response = client.get(f"/groups/{group_id}/expenses/99999/shares")
    assert response.status_code == 404, f"Shares of bill 99999 answered {response.status_code}. It doesn't exist."


def test_your_tests_catch_a_lost_paisa():
    assert YOUR_TESTS.exists(), "There's no tests/test_splitting.py yet."
    code, _ = run_your_tests("lost_paisa")
    assert code != 0, (
        "split_paise() lost the spare paise (₹1,000 three ways came to 99,999 paise), but all your tests still pass. "
        "Add a test that the shares add up."
    )


def test_your_tests_catch_lumpy_shares():
    assert YOUR_TESTS.exists(), "There's no tests/test_splitting.py yet."
    code, _ = run_your_tests("lumpy")
    assert code != 0, (
        "split_paise() gave all the spare paise to one person (₹100 between 7: one pays 14.32, the rest 14.28), "
        "but all your tests still pass. Add a test that no two shares are more than a paisa apart, "
        "with a split that leaves more than one paisa spare."
    )
