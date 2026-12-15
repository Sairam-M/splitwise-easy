## Step 1: Read the mess

Five friends just got back from Goa: Arjun, Priya, Kabir, Meera and Rohan. Nobody agrees on who owes what.

> **Arjun:** I've put the whole trip in a sheet. By my count, you all owe me ₹1,300.
>
> **Kabir:** My copy says ₹100. 🤷
>
> **Arjun:** Then one of us is wrong. Can someone check before we pay anyone?
>
> **Priya:** That's why Arjun started building us an app. Until then, the sheet is in the repo.

You know a bit of Python, so it's your job to check. Before writing any code, find out what the trip *actually* cost and who's right.

**Kind of "why" in this step:** explain it back. You'll show you understand the problem by pinning down its real numbers and finding why two copies of the same sheet disagree.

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

1. Before you save, there's this from Arjun:

    > **Arjun:** Hey, please don't change things on `main`. That's where my code lives, and I don't want surprises.
    >
    > **You:** Fair. I'll work on my own branch, then.
    >
    > **Arjun:** Perfect. Call it `trip-app`, and keep all your work there.

    A **branch** is your own line of changes. Work on `trip-app` can't break what's on `main`, and it can be merged in later.

1. Click **Commit changes…**. In the dialog, choose **Create a new branch for this commit**, name it `trip-app`, and click **Propose changes**. GitHub may then offer to open a pull request. You don't need one yet, so you can leave that page.

1. Come back to this issue. Mona checks your numbers in about 20 seconds and replies here. If something's off, edit `trip_facts.py` again on the `trip-app` branch and commit.

<details>
<summary>Having trouble? 🤷</summary><br/>

- **The total is off:** look for two rows with the same date, description, payer and amount.
- **Arjun's balance is off:** a share is the amount divided by the number of names in `split_between`. Arjun isn't in every row.
- **Nothing happened after committing:** make sure the commit went to `trip-app`, not `main`. The branch picker at the top left of the file view shows which branch you're on.

</details>
