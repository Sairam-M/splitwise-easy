"""Splitwise for the Goa trip: the API lives here."""

from fastapi import FastAPI

app = FastAPI(title="Trip Splitwise")


@app.get("/health")
def health():
    # TODO (step 1): return {"status": "ok", "app": "splitwise"}
    return {}
