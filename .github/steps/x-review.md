## Review

The Goa trip app is running. You've built an API that keeps the trip's money straight and survives a restart.

Here's what you did:

- Read real, messy data before writing code, and found the row entered twice
- Set up a project that runs the same on every machine (venv, pinned requirements)
- Planned an API with the people who'll use it, then built your part of the plan
- Designed REST endpoints with the right methods and status codes, PUT and PATCH included
- Validated input, so a bad bill gets a 422 instead of a wrong balance
- Wrote tests that catch real bugs, and proved it each time Mona put one back
- Kept the trip in SQLite with plain SQL, and changed the tables with a migration
- Worked out balances and who pays whom, and explained why it works

### Self-check with your AI assistant

Copy this into your AI app (ChatGPT, Claude, Copilot Chat or any other). It's for your own practice, and nobody grades it.

```text
I just built a small FastAPI expense-splitting API with SQLite and plain SQL.
Topics covered: reading messy data before coding; virtual environments and pinned
requirements; REST methods and status codes (201, 404, 409, 422); PUT vs PATCH;
Pydantic validation; writing tests that catch bugs; SQL from Python with
placeholders; schema migrations with a version number; working out balances
instead of storing them; rounding money; settling debts with a greedy rule.

Act as an interviewer for a junior backend role. For each question, invent a
small scenario of your own, about a different app from mine (a library, a gym,
a food delivery service...), and ask me how I'd handle it. Ask one question at a
time and wait for my answer. Then tell me what was right, what was missing, and
ask the next question. Stop after 8 questions and summarise what I should revise.
```

### What's next?

**Splitwise (medium):** months later, three of the friends share a flat. Transactions, a debugging hunt, settling up, and a slow history page.
