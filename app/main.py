"""Splitwise for the Goa trip: the API lives here."""

from fastapi import FastAPI

from app.splitting import share

app = FastAPI(title="Trip Splitwise")

# TODO (step 3): keep a count of how many splits this server has done.


@app.get("/health")
def health():
    # TODO (step 3): return {"status": "ok", "app": "splitwise", "splits_done": <the count>}
    return {}


# TODO (step 3): add GET /split?amount=...&people=... that returns {"share": ...}
# using share() from app/splitting.py, and adds one to the count.
