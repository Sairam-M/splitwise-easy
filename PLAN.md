# The plan

Notes from the Saturday planning call. Arjun put in what people said in the chat; you're taking the notes.

Goal: **settle Goa before Priya's rent is due on the 1st.**

## What we need

| Wish | Who | Method | Path | Body |
| --- | --- | --- | --- | --- |
| Keep the flat separate from Goa | Priya | `POST` | `/groups` | `{"name": "Goa trip"}` |
| Put people in a group | Arjun | `POST` | `/groups/{group_id}/members` | `{"name": "Arjun"}` |
| See who's in a group | Arjun | `GET` | `/groups/{group_id}` |  |
| Add a bill the second I pay | Kabir | `POST` | `/groups/{group_id}/expenses` | an expense |
| Show me just the bills I paid | Kabir | `GET` | `/groups/{group_id}/expenses?paid_by=Kabir` |  |
| Fix a bill (whole) | Kabir | `PUT` | `/groups/{group_id}/expenses/{expense_id}` | a whole expense |
| Fix a bill (part) | Meera | `PATCH` | `/groups/{group_id}/expenses/{expense_id}` | only what changes |
| See what I owe | Meera | `GET` | `/groups/{group_id}/balances` |  |
| Know when we're all square | Rohan | `GET` | `/groups/{group_id}/balances` |  |
| Who pays whom | Rohan | `GET` | `/groups/{group_id}/settle-up` |  |
| Export to a spreadsheet | You |  |  |  |

## Things

What the app keeps track of, what each one holds, and whether we store it or work it out.

- **Group:** an id and a name. Stored.
- **Member:** a name, inside a group. Stored.
- **Expense:** description, amount, who paid, who shares it, category. Stored.
- **Balance:** what each person owes or is owed. Worked out from expenses.
- **Payment:** who pays whom, and how much. Worked out from balances.

## Open questions

- Someone added twice?
- A group that doesn't exist?
- "kabir" all small in a bill?
