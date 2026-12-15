"""Step 1 why (explain it back): why Arjun and Kabir disagree."""

import trip_facts


def test_found_the_duplicate():
    assert trip_facts.DUPLICATE_ID is not None, "Fill in DUPLICATE_ID in trip_facts.py."
    assert trip_facts.DUPLICATE_ID == 7, (
        "Not quite. Look for two rows with the same date, description, payer "
        "and amount. Which one came later?"
    )
