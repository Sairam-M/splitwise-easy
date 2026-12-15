## Step 1: Read the mess

<!-- Kind of why (for authors): Explain it back: pin down the real numbers and why two copies disagree -->

Five friends just got back from Goa: Arjun, Priya, Kabir, Meera and Rohan. Nobody agrees on who owes what.

> **Arjun:** Okay, I finally put the whole trip into one sheet 📊 By my count, you all owe me ₹1,300. No rush… but also, a little rush 😄
>
> **Kabir:** Hang on, I've got a copy too, and mine says ₹100?
>
> **Meera:** Same trip, same sheet, two answers. Classic us.
>
> **Arjun:** Before anyone pays anyone, can someone who's good with numbers take a look?
>
> **Priya:** You're the Python person here. Want to settle this one? The sheet's in the repo Arjun set up for that app he keeps promising us 😉

So the group's looking at you. Before writing any code, find out what the trip *actually* cost and who's right.

### 📖 Theory: understand the problem before the code

Every real project starts with someone else's messy data: a spreadsheet, an export, a pile of receipts. Engineers who read it first build the right thing. Engineers who skip it build an app that faithfully repeats the same mistakes.

The sheet has one row per expense:

- `paid_by`: who paid
- `amount_inr`: how much, in rupees
- `split_between`: who shares it, separated by `;`

A person's **balance** is what they paid minus their share of everything they were part of. Positive means they're owed money, and negative means they owe.

### ⌨️ Activity: check the numbers in your browser

Everything in this step happens on GitHub. You don't need to set anything up yet.

1. In **your copy** of this repository, open the **Code** tab and click `data/goa-trip.csv`. GitHub shows it as a table. Read through every row.

1. Work out three things. You can use a calculator, or download the file and open it in Excel or Google Sheets.
    - The trip's real total
    - Arjun's real balance
    - The row that was entered twice, which is why Kabir's copy disagrees

1. Open `trip_facts.py` and click the ✏️ pencil icon to edit it. Replace each `None` with your answer.

1. Before you save, a message pops up from Arjun:

    > **Arjun:** Oh, one small favour before you save anything: could you keep your changes off `main`? That's where my app code lives, and I'd hate for us to trip over each other.
    >
    > **You:** Makes sense. I'll work on a branch of my own.
    >
    > **Arjun:** You're the best 🙌 Call it `trip-app`? Then everything you do stays in one place, and we can bring it into `main` when it's ready.

    A **branch** is your own line of changes. Work on `trip-app` can't break what's on `main`, and it can be merged in later.

1. Click **Commit changes…**. In the dialog, choose **Create a new branch for this commit**, name it `trip-app`, and click **Propose changes**. GitHub may then offer to open a pull request. You don't need one yet, so you can leave that page.

1. Come back to this issue. Mona checks your numbers in about 20 seconds and replies here. If something's off, edit `trip_facts.py` again on the `trip-app` branch and commit.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **The total is off:** look for two rows with the same date, description, payer and amount.
- **Arjun's balance is off:** a share is the amount divided by the number of names in `split_between`. Arjun isn't in every row.
- **Nothing happened after committing:** make sure the commit went to `trip-app`, not `main`. The branch picker at the top left of the file view shows which branch you're on.

</details>
