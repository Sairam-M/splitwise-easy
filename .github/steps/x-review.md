## Review

The Goa trip app is running. You've built an API that keeps the trip's money straight and survives a restart.

Here's what you did:

- Read real, messy data before writing code, and found why two copies disagreed
- Set up a project that runs the same on every machine (venv, pinned requirements)
- Designed REST endpoints with the right methods and status codes
- Validated input, including money, and split it without losing a paisa
- Wrote tests that catch real bugs
- Stored data with SQLAlchemy, and changed the schema with a migration

### Self-check with your AI assistant

Copy this into your AI app (ChatGPT, Claude, Copilot Chat or any other). It's for your own practice, and nobody grades it.

```text
I just built a small FastAPI + SQLAlchemy expense-splitting API. Topics covered:
reading messy data before coding; virtual environments and pinned requirements; scripts vs servers; REST methods and
status codes (201, 404, 409, 422); PUT vs PATCH; Pydantic validation; Decimal vs
float for money; writing behaviour tests; SQLAlchemy models and relations; Alembic
migrations.

Act as an interviewer for a junior backend role. Ask me one common interview
question on these topics at a time. Wait for my answer before giving feedback.
Then tell me what was right, what was missing, and ask the next question.
Stop after 8 questions and summarise what I should revise.
```

### What's next?

**Splitwise (medium):** months later, three of the friends share a flat. Transactions, a debugging hunt, settling up, and a slow history page.
