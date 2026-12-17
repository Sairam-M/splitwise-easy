"""Splitwise for the Goa trip: the API lives here."""
from fastapi import FastAPI
from pydantic import BaseModel

from app.splitting import share

app = FastAPI(title="Trip Splitwise")

groups = {}


class NewGroup(BaseModel):
    name: str


@app.get("/health")
def health():
    """Says the server is up. Monitoring tools call this every few seconds."""
    return {"status": "ok", "app": "splitwise"}


@app.get("/split")
def split(amount: float, people: int):
    """Splits one expense equally between people."""
    return {"share": share(amount, people)}


@app.post("/groups", status_code=201)
def create_group(group: NewGroup):
    """Creates a group, like "Goa trip"."""
    group_id = len(groups) + 1
    groups[group_id] = {"id": group_id, "name": group.name}
    return groups[group_id]

