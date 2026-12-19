"""Puts an old bug back into the app, so step 8 can check that your tests catch it.

Mona's step 8 check loads this with `pytest -p tests.bugs_for_step_08`, with BUG set
to one of the names below. You never need to run it yourself.
"""

import os

from fastapi import HTTPException
from pydantic import BaseModel

import app.main as main


class Member(BaseModel):
    name: str


def lets_in_a_second_arjun(group_id: int, member: Member):
    if group_id not in main.groups:
        raise HTTPException(status_code=404, detail="Group not found")
    main.groups[group_id]["members"].append(member.name.strip())
    return main.groups[group_id]


def forgets_to_tidy_names(group_id: int, member: Member):
    if group_id not in main.groups:
        raise HTTPException(status_code=404, detail="Group not found")
    if member.name in main.groups[group_id]["members"]:
        raise HTTPException(status_code=409, detail="Already in this group")
    main.groups[group_id]["members"].append(member.name)
    return main.groups[group_id]


def rohans_slip(group_id: int, member: Member):
    if group_id not in main.groups:
        raise HTTPException(status_code=404, detail="Group not found")
    name = member.name.strip().title()
    if name in main.groups[group_id]["members"]:
        raise HTTPException(status_code=409, detail="Already in this group")
    main.groups[group_id]["members"].append(member.name)
    return main.groups[group_id]


def crashes_on_a_missing_group(group_id: int):
    return main.groups[group_id]


BUGS = {
    "second_arjun": ("POST", "/groups/{group_id}/members", lets_in_a_second_arjun, 201),
    "untidy_names": ("POST", "/groups/{group_id}/members", forgets_to_tidy_names, 201),
    "rohans_slip": ("POST", "/groups/{group_id}/members", rohans_slip, 201),
    "missing_group": ("GET", "/groups/{group_id}", crashes_on_a_missing_group, 200),
}

bug = os.environ.get("BUG")
if bug in BUGS:
    method, path, endpoint, status = BUGS[bug]
    main.app.add_api_route(path, endpoint, methods=[method], status_code=status)
    main.app.router.routes.insert(0, main.app.router.routes.pop())
