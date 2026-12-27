## Step 6: Plan the app together

<!-- Kind of why (for authors): Trade-offs: design before you build. Balances are calculated, not stored; a path identifies a record and a query string narrows a list -->

The app can make groups now. Back in the group chat:

> **Priya:** Okay, real deadline: my rent is due on the 1st, and ₹30,000 of it went on the villa 😬 Can we please settle Goa before then?
>
> **Arjun:** We can! But I keep adding bits as people ask, and I've lost track of what's left. Chai and laptops on Saturday? Let's plan the whole app properly, then build.
>
> **Meera:** A planning meeting I can actually help with? I'm in ☕

It's Saturday, and everyone's on a call. Arjun has pushed a `PLAN.md` to the repo with what people said in the chat. Pull it up on your copy: you're taking the notes.

> **Arjun:** Right, chai's here. Let's start planning ☕ Three questions, in order. What do we need? What are the *things* the app has to remember? And what can we do with them? By the end, we'll have one plan everyone builds from.

### ⌨️ Activity: what do we need?

> **Arjun:** Question one, and forget code for a minute. What should the app let you *do*?
>
> **Meera:** Open it and see what I owe. That's it. That's all I want 😅
>
> **Kabir:** Add a bill the second I pay, so I don't forget it. Or add it twice 🙈 Oh, and show me just the bills *I* paid. I swear I'm not the problem.
>
> **Priya:** Keep the flat's bills separate from Goa.
>
> **Rohan:** Know when we're all square, so I can stop thinking about it.

1. Open `PLAN.md`. The friends' wishes are in the table under **What we need**, with who wished for each. Add a row with one of your own: something you'd want from a bill-splitting app.

> **Arjun:** Keep them coming. If one isn't needed to settle Goa by the 1st, we'll park it under **Open questions** and come back to it.

### ⌨️ Activity: what are the things?

> **Arjun:** Question two. Every wish is about some *thing*: a bill, a group, a person. The app has to remember those things, and everything it does is adding one, showing one, or working something out from them. So if we get the things right, the rest follows.
>
> **Meera:** Like the Goa trip itself? We already made that.
>
> **Arjun:** Exactly. The Goa trip is a **group**, and the app keeps its id and its name. Priya's flat would be another group.

1. Your turn first: under **Things** in `PLAN.md`, list the other things you can spot in the wishes. Look for the nouns. For each one, write a few words on what it holds, the way a group has an id and a name.

1. Then mark each one: does the app **store** it, or can it **work it out** from the others?

<details>
<summary>Compare with the group's list</summary><br/>

- **Group:** an id, a name, and its members. *(Goa trip, Flat 4B)*
- **Member:** a person's name, inside a group.
- **Expense:** what it was for, the amount, who paid, and who shares it. *(the villa: ₹30,000, paid by Priya, shared by all five)*
- **Balance:** what each person is owed, or owes.

</details>

How did you mark Balance? The friends didn't agree either:

> **Kabir:** Easy. We keep a balance for each person and update it every time someone adds a bill.
>
> **Priya:** And when someone fixes a bill? Like when *somebody* types ₹60,000 for dinner instead of ₹6,000? Then every balance it touched is wrong, and we have to remember to fix them all.
>
> **Kabir:** …that was hypothetical, right? 😶
>
> **Arjun:** 😂 Priya's right. Balances come *from* the expenses. If we work them out fresh every time someone asks, they can never be out of date. So we store groups, members and expenses, and we **calculate** balances.

That's **data modelling**: deciding which things to store, what each one holds, and what you can work out from the rest instead of storing it twice. Your list of things becomes the app's shapes, like `NewGroup`, and later its database tables.

Here's the model so far. A group holds its members and its expenses, and balances are worked out from the expenses, never stored:

```mermaid
flowchart LR
    G["Group<br/>id, name"] --> M["Members<br/>names"]
    G --> E["Expenses<br/>description, amount,<br/>paid by, shared by"]
    E -. worked out from .-> B(["Balances<br/>not stored"])
```

1. Under **Things** in `PLAN.md`, fix anything you marked differently, and note *why* balances are worked out.

### ⌨️ Activity: what can we do with them?

> **Arjun:** Question three. Each wish becomes a **request**: a method and a path, plus a body if it sends data. The whole list is our **contract**: the promise of what the server accepts and answers. I added two wishes nobody said out loud, but we'll need them: put people in a group, and see who's in it.
>
> **Priya:** Wait. If my flat and Goa are both groups, how does the app know which one I mean?
>
> **Arjun:** Same way the postman knows your flat from the one next door: each has its own number. `/groups/1` is Goa, `/groups/2` is your flat. In the plan we don't know the number yet, so we leave a blank to fill in: `/groups/{group_id}`.

A part of the path that changes from request to request, like that blank, is a **path parameter**. In the plan, you write it as a name in curly brackets. When you build it, the code fills the blank with the real number.

Turning a wish into a request comes down to three questions:

1. **Which thing is it about?** That's the path: the thing's name, in plural, like `/groups`. Things that live inside a group go under that group's path: `/groups/{group_id}/...`
1. **Is it adding something new, or looking?** Adding is `POST`, and it answers `201`. Looking is `GET`, and it answers `200`.
1. **Does it send data?** Then it has a body, shaped like the thing in your **Things** list.

The first row is already done, from step 5: Priya's wish needs groups, and `POST /groups` makes one.

1. Your turn first: fill in the **Method**, **Path** and **Body** for every other row of the table in `PLAN.md`. Two wishes might need the same request.

> **Kabir:** I did mine already 😎 `GET /group?id=1` to see a group, and `POST /addExpense` to add a bill. Easy to read!
>
> **Arjun:** Easy for *us*. But most APIs follow the same habits, so anyone can guess our paths, and these break two of them. A query string, like the `?amount=` from step 4, is for narrowing a list down: your "just the bills I paid" is `?paid_by=Kabir`. Picking out *one* group is the path's job. And `POST` already means "add", so `addExpense` says it twice.

Here's one request from the contract, taken apart:

```text
GET  /groups/1/expenses  ?paid_by=Kabir
 │    │                   └── query string: narrows the list down
 │    └── path: which thing (group 1's expenses)
 └── method: what to do (look)
```

<details>
<summary>Compare with the group's contract</summary><br/>

| Wish | Who | Method | Path | Body |
| --- | --- | --- | --- | --- |
| Keep the flat separate from Goa | Priya | `POST` | `/groups` | `{"name": "Goa trip"}` |
| Put people in a group | Arjun | `POST` | `/groups/{group_id}/members` | `{"name": "Arjun"}` |
| See who's in a group | Arjun | `GET` | `/groups/{group_id}` | |
| Add a bill the second I pay | Kabir | `POST` | `/groups/{group_id}/expenses` | `{"description": "Villa", "amount": 30000, "paid_by": "Priya", "shared_by": ["Arjun", "Priya", "Kabir", "Meera", "Rohan"]}` |
| Show me just the bills I paid | Kabir | `GET` | `/groups/{group_id}/expenses?paid_by=Kabir` | |
| See what I owe | Meera | `GET` | `/groups/{group_id}/balances` | |
| Know when we're all square | Rohan | `GET` | `/groups/{group_id}/balances` | |

"See who's in a group" is `GET /groups/{group_id}`, not `.../members`: the members are part of the group, so showing the group shows them, along with its name. Every `POST` answers `201`, and every `GET` answers `200`. Balances only have a `GET`: nobody adds a balance, because it's worked out.

</details>

1. Everyone builds against the same contract, so the group agrees on these exact paths. Where yours differ, change your rows to match. Your own wish can stay as it is.

> **Rohan:** What happens if someone adds Arjun twice? Or opens a group that doesn't exist?
>
> **Arjun:** Great questions. No answers yet 😄 Park them.
>
> **Rohan:** Then they're mine. Every open question gets an answer before the 1st.

1. Under **Open questions** in `PLAN.md`, write down Rohan's two questions, and any of your own. They'll get answered as the app gets built.

> **Meera:** I understood the whole app from one table. Who knew 😄
>
> **Arjun:** That's the plan. Now there's a lot to build, and 2 weeks to rent day. Let's split it up.

### ⌨️ Activity: practise on a new app

Planning gets easier with practice, and every app starts the same way: wishes, things, requests. If you want another go, an AI chat can play the friends.

<details>
<summary>Practise with an AI chat 🤖</summary><br/>

Copy this into any AI chat:

```text
I'm learning to plan a small web API. Make up a short, everyday scenario: a few people who want a simple app, each saying one thing they want from it, in their own words (no technical terms). Then stop and let me work. I'll reply with (1) the things the app should store, what each one holds, and anything it should work out instead of storing, and (2) a contract: one row per wish, with a method, a path and a body. Don't show me an answer. Check my plan one point at a time: ask me about any wish I missed, anything I stored that could be worked out, any path that uses a query string to pick out one record, or any verb in a path. Let me fix each one myself before you move on. At the end, show me your version to compare.
```

Keep your practice notes out of `PLAN.md`: that file is the group's plan.

</details>

### ⌨️ Activity: check and push

1. Run this step's tests. They read your `PLAN.md` and check the contract rows. If one fails, its message says which row is off: fix it, and run them again.

    ```bash
    python -m pytest tests/test_step_06_app.py tests/test_step_06_why.py
    ```

1. Commit and push, so the group has your notes.

    ```bash
    git add -A
    git commit -m "Plan the app together"
    git push
    ```

1. Come back to this issue. Mona checks your work and posts step 7.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **The diagram shows as text:** it draws on GitHub. In VS Code, the preview may not draw it, and that's fine.
- **A test says a row is missing:** each row needs its method and path on the same line, like `| POST | /groups/{group_id}/members |`. Compare yours with the group's contract, character by character.
- **A test mentions a verb in a path:** the method already says the action. `/groups/{group_id}/expenses`, not `/groups/{group_id}/addExpense`.

</details>

*Stuck, or something looks wrong? [Tell me here](https://github.com/Sairam-M/splitwise-easy/issues/new?title=Step%206%3A%20&body=What%20were%20you%20trying%20to%20do%3F%0A%0AWhat%20happened%20instead%3F%0A%0ALink%20to%20your%20copy%20%28if%20it%27s%20public%29%3A). I usually reply within a few days.*
