"""Splitwise for the Goa trip: the API lives here."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app import db
from app.splitting import balances, settle_up, share

app = FastAPI(title="Trip Splitwise")
db.create_tables()
db.migrate()


class NewGroup(BaseModel):
    name: str


class NewMember(BaseModel):
    name: str


class NewExpense(BaseModel):
    description: str
    amount: float = Field(gt=0)
    paid_by: str
    shared_by: list[str]
    category: str = "other"


class ExpenseChanges(BaseModel):
    description: str | None = None
    amount: float | None = Field(default=None, gt=0)
    paid_by: str | None = None
    shared_by: list[str] | None = None
    category: str | None = None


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
    group_id = db.add_group(group.name)
    return get_group(group_id)


@app.post("/groups/{group_id}/members", status_code=201)
def add_member(group_id: int, member: NewMember):
    """Adds one person to a group."""
    group = get_group(group_id)
    name = member.name.strip().title()
    if name in group["members"]:
        raise HTTPException(status_code=409, detail=f"{name} is already in this group")
    db.add_member(group_id, name)
    return get_group(group_id)


@app.get("/groups/{group_id}")
def get_group(group_id: int):
    """Shows one group and who's in it."""
    group = db.find_group(group_id)
    if group is None:
        raise HTTPException(status_code=404, detail="Group not found")
    return group


@app.post("/groups/{group_id}/expenses", status_code=201)
def add_expense(group_id: int, expense: NewExpense):
    """Records one expense in a group."""
    check_members(group_id, expense.paid_by, expense.shared_by)
    expense_id = db.add_expense(group_id, expense.model_dump())
    return find_expense(group_id, expense_id)


@app.get("/groups/{group_id}/expenses")
def list_expenses(group_id: int, paid_by: str | None = None):
    """Lists a group's expenses, or only the ones one person paid."""
    get_group(group_id)
    bills = db.group_expenses(group_id)
    if paid_by is None:
        return bills
    return [e for e in bills if e["paid_by"] == paid_by]


@app.put("/groups/{group_id}/expenses/{expense_id}")
def replace_expense(group_id: int, expense_id: int, expense: NewExpense):
    """Replaces a whole bill."""
    find_expense(group_id, expense_id)
    check_members(group_id, expense.paid_by, expense.shared_by)
    db.save_expense(expense_id, expense.model_dump())
    return find_expense(group_id, expense_id)


@app.patch("/groups/{group_id}/expenses/{expense_id}")
def change_expense(group_id: int, expense_id: int, changes: ExpenseChanges):
    """Changes only the fields you send, and keeps the rest."""
    record = find_expense(group_id, expense_id)
    new = changes.model_dump(exclude_unset=True)
    check_members(group_id, new.get("paid_by", record["paid_by"]), new.get("shared_by", record["shared_by"]))
    record.update(new)
    db.save_expense(expense_id, record)
    return find_expense(group_id, expense_id)


@app.get("/groups/{group_id}/balances")
def group_balances(group_id: int):
    """What each person is owed (positive) or owes (negative)."""
    group = get_group(group_id)
    return balances(group["members"], db.group_expenses(group_id))


@app.get("/groups/{group_id}/settle-up")
def group_settle_up(group_id: int):
    """Who pays whom, so everyone is square."""
    return settle_up(group_balances(group_id))


def find_expense(group_id: int, expense_id: int):
    get_group(group_id)
    record = db.find_expense(group_id, expense_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    return record


def check_members(group_id: int, paid_by: str, shared_by: list[str]):
    members = get_group(group_id)["members"]
    for person in [paid_by] + shared_by:
        if person not in members:
            raise HTTPException(status_code=422, detail=f"{person} isn't in this group")
