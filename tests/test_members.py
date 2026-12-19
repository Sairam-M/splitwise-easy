from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def make_goa_trip():
    return client.post("/groups", json={"name": "Goa trip"}).json()["id"]


def test_add_a_member():
    group_id = make_goa_trip()
    response = client.post(f"/groups/{group_id}/members", json={"name": "Arjun"})
    assert response.status_code == 201
    assert response.json()["members"] == ["Arjun"]


def test_same_name_twice_is_409():
    group_id = make_goa_trip()
    client.post(f"/groups/{group_id}/members", json={"name": "Arjun"})
    response = client.post(f"/groups/{group_id}/members", json={"name": "Arjun"})
    assert response.status_code == 409


def test_missing_group_is_404():
    response = client.get("/groups/99999")
    assert response.status_code == 404


def test_messy_names_are_the_same_person():
    group_id = make_goa_trip()
    client.post(f"/groups/{group_id}/members", json={"name": "Arjun"})
    for twin in [" Arjun", "ARJUN"]:
        response = client.post(f"/groups/{group_id}/members", json={"name": twin})
        assert response.status_code == 409


def test_messy_name_first():
    group_id = make_goa_trip()
    client.post(f"/groups/{group_id}/members", json={"name": " arjun"})
    response = client.post(f"/groups/{group_id}/members", json={"name": "Arjun"})
    assert response.status_code == 409
