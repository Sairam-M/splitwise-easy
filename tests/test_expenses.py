from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

FIVE = ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]


def make_goa_trip():
    group_id = client.post("/groups", json={"name": "Goa trip"}).json()["id"]
    for name in FIVE:
        client.post(f"/groups/{group_id}/members", json={"name": name})
    return group_id


def dinner(amount):
    return {"description": "Dinner", "amount": amount, "paid_by": "Kabir", "shared_by": FIVE}


def test_add_an_expense():
    group_id = make_goa_trip()
    response = client.post(f"/groups/{group_id}/expenses", json=dinner(6000))
    assert response.status_code == 201


def test_negative_amount_is_422():
    group_id = make_goa_trip()
    response = client.post(f"/groups/{group_id}/expenses", json=dinner(-6000))
    assert response.status_code == 422


def test_stranger_is_422():
    group_id = make_goa_trip()
    bill = dinner(6000)
    bill["paid_by"] = "Rahul"
    response = client.post(f"/groups/{group_id}/expenses", json=bill)
    assert response.status_code == 422


def test_patch_stranger_is_422():
    group_id = make_goa_trip()
    expense_id = client.post(f"/groups/{group_id}/expenses", json=dinner(6000)).json()["id"]
    response = client.patch(f"/groups/{group_id}/expenses/{expense_id}", json={"paid_by": "Rahul"})
    assert response.status_code == 422


def test_patch_is_saved():
    group_id = make_goa_trip()
    expense_id = client.post(f"/groups/{group_id}/expenses", json=dinner(60000)).json()["id"]
    client.patch(f"/groups/{group_id}/expenses/{expense_id}", json={"amount": 6000})
    bills = client.get(f"/groups/{group_id}/expenses").json()
    assert bills[0]["amount"] == 6000


def test_bill_has_a_category():
    group_id = make_goa_trip()
    bill = dinner(6000)
    bill["category"] = "food"
    response = client.post(f"/groups/{group_id}/expenses", json=bill)
    assert response.json()["category"] == "food"
    plain = client.post(f"/groups/{group_id}/expenses", json=dinner(6000))
    assert plain.json()["category"] == "other"


def test_balances_add_to_zero():
    group_id = client.post("/groups", json={"name": "Station taxi"}).json()["id"]
    for name in ["Meera", "Kabir", "Rohan"]:
        client.post(f"/groups/{group_id}/members", json={"name": name})
    client.post(f"/groups/{group_id}/expenses", json={
        "description": "Chai", "amount": 100, "paid_by": "Kabir", "shared_by": ["Meera", "Kabir", "Rohan"],
    })
    balances = client.get(f"/groups/{group_id}/balances").json()
    assert balances["Kabir"] == 66.67
    assert abs(sum(balances.values())) <= 0.01 * len(balances)
