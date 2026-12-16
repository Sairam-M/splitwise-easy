"""Splitwise for the Goa trip: the API lives here."""

from fastapi import FastAPI

app = FastAPI(title="Trip Splitwise")


@app.get("/health")
def health():
    """Says the server is up. Monitoring tools call this every few seconds."""
    return {"status": "ok", "app": "splitwise"}
