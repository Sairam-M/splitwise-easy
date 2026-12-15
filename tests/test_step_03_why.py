"""Step 3 why (under the hood): a server keeps running, so it remembers between requests."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_server_remembers_between_requests():
    before = client.get("/health").json().get("splits_done")
    assert isinstance(before, int), "/health needs a whole-number splits_done first."
    client.get("/split", params={"amount": 6000, "people": 5})
    client.get("/split", params={"amount": 3600, "people": 3})
    after = client.get("/health").json().get("splits_done")
    assert after == before + 2, (
        f"Two splits should add 2 to splits_done (it went from {before} to {after}). "
        "Is the count stored outside the function, so it lives as long as the server?"
    )
