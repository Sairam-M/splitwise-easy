"""Splitwise for the Goa trip: the API lives here."""
from fastapi import FastAPI

from app.splitting import share

app = FastAPI(title="Trip Splitwise")


@app.get("/health")
def health():
    """Says the server is up. Monitoring tools call this every few seconds."""
    return {"status": "ok", "app": "splitwise"}


@app.get("/split")
def split(amount: float, people: int):
    """Splits one expense equally between people."""
    return {"share": share(amount, people)}
