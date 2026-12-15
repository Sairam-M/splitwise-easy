"""Step 3 why (under the hood): the docs page is generated from your code."""

from app.main import app


def test_health_is_described_in_the_docs():
    operation = app.openapi()["paths"]["/health"]["get"]
    description = (operation.get("description") or "").strip()
    assert description, (
        "/docs doesn't describe /health yet. Add a docstring (a \"\"\"short sentence\"\"\" "
        "as the first line inside the function), then refresh /docs."
    )
