"""Puts broken versions of split_paise() back, so step 11 can check that your tests catch them.

Mona's step 11 check loads this with `pytest -p tests.bugs_for_step_11`, with BUG set
to one of the names below. You never need to run it yourself.
"""

import os

import app.splitting as splitting


def loses_the_spare_paise(total_paise, people):
    return [total_paise // people] * people


def gives_every_spare_paisa_to_one_person(total_paise, people):
    base = total_paise // people
    return [base + total_paise % people] + [base] * (people - 1)


BUGS = {"lost_paisa": loses_the_spare_paise, "lumpy": gives_every_spare_paisa_to_one_person}

if os.environ.get("BUG") in BUGS:
    splitting.split_paise = BUGS[os.environ["BUG"]]
