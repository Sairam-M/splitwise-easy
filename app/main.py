"""Splitwise for the Goa trip: the API lives here."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.splitting import share

app = FastAPI(title="Trip Splitwise")

groups = {}
expenses = {}


class NewGroup(BaseModel):
    name: str


class NewMember(BaseModel):
    name: str


class NewExpense(BaseModel):
    description: str
    amount: float = Field(gt=0)
    paid_by: str
    shared_by: list[str]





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
    expenses[group_id] = []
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




@app.post("/groups/{group_id}/expenses", status_code=201)
def add_expense(group_id: int, expense: NewExpense):
    """Records one expense in a group."""
    if group_id not in groups:
        raise HTTPException(status_code=404, detail="Group not found")
    for person in [expense.paid_by] + expense.shared_by:
        if person not in groups[group_id]["members"]:
            raise HTTPException(status_code=422, detail=f"{person} isn't in this group")
    bills = expenses[group_id]
    record = expense.model_dump()
    record["id"] = len(bills) + 1
    bills.append(record)
    return record


@app.get("/groups/{group_id}/expenses")
def list_expenses(group_id: int, paid_by: str | None = None):
    """Lists a group's expenses, or only the ones one person paid."""
    if group_id not in groups:
        raise HTTPException(status_code=404, detail="Group not found")
    if paid_by is None:
        return expenses[group_id]
    return [e for e in expenses[group_id] if e["paid_by"] == paid_by]

