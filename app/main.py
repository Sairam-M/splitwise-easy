"""Splitwise for the Goa trip: the API lives here."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.splitting import share

app = FastAPI(title="Trip Splitwise")

groups = {}


class NewGroup(BaseModel):
    name: str


class NewMember(BaseModel):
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
    groups[group_id] = {"id": group_id, "name": group.name, "members": []}
    return groups[group_id]



@app.post("/groups/{group_id}/members", status_code=201)
def add_member(group_id: int, member: NewMember):
    """Adds one person to a group."""
    if group_id not in groups:
        raise HTTPException(status_code=404, detail="Group not found")
    name = member.name.strip().title()
    if name in groups[group_id]["members"]:
        raise HTTPException(status_code=409, detail=f"{name} is already in this group")
    groups[group_id]["members"].append(name)
    return groups[group_id]


@app.get("/groups/{group_id}")
def get_group(group_id: int):
    """Shows one group and who's in it."""
    if group_id not in groups:
        raise HTTPException(status_code=404, detail="Group not found")
    return groups[group_id]
