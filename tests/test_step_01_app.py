"""Step 1: the real numbers behind the trip spreadsheet."""

import trip_facts


def test_total_spend():
    assert trip_facts.TOTAL_SPEND is not None, "Fill in TOTAL_SPEND in trip_facts.py."
    assert trip_facts.TOTAL_SPEND == 64000, (
        "Not quite. Add up amount_inr for every row, but count the dinner that "
        "was entered twice only once."
    )


def test_arjun_net():
    assert trip_facts.ARJUN_NET is not None, "Fill in ARJUN_NET in trip_facts.py."
    assert trip_facts.ARJUN_NET == 1300, (
        "Not quite. Add what Arjun paid, then subtract his share of every row "
        "where he's in split_between (amount divided by the number of people). "
        "Skip the duplicate row."
    )
