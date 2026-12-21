# Explain it back

Your friends' questions, before they pay. Answer each one in your own words, as you'd say it to them: a few sentences, no code needed. Replace each `Your answer here.` line.

## Meera: "Why does the app work my balance out every time I ask? Wouldn't it be faster to save it?"

A saved balance would be one more copy of the truth, and it goes out of date the moment someone fixes a bill, like Kabir's dinner. Working it out from the bills each time means a fix to one bill fixes everyone's balance straight away. With a trip this size, adding up a dozen bills takes no time at all.

## Arjun: "Why would my laptop have crashed if you'd only put the new column in create_tables(), and what does a migration do differently?"

create_tables() says CREATE TABLE IF NOT EXISTS, so on your old trip.db the table was already there and SQLite skipped it, new column and all. The app then asked for a column your file didn't have. A migration is a numbered change that runs once on every database that hasn't had it, and the database remembers the number in user_version, so your old rows stay and only the column is added.

## Rohan: "How do you know these payments really square us up?"

Every bill adds its amount to the payer and takes the same total off the people sharing it, so all the balances add up to zero, give or take a paisa from rounding. Each payment moves money from the person who owes the most to the person owed the most, and the list stops when everyone is within a paisa of zero. The list is worked out from the balances, so once you've paid and nobody changes a bill, there's nothing left to pay.

## Priya: "₹1,000 between three doesn't split evenly. Why don't the three balances add up to exactly zero, and why is that okay?"

Each share is ₹333.333…, and money only has two places, so every balance is rounded at the end. The payer ends at 666.67 and the other two at −333.33, which leaves one paisa that belongs to nobody. Nobody can pay a third of a paisa, so being within a paisa of zero counts as square.

## Kabir: "Name one bug your tests would catch if someone broke the app tomorrow. How would you know?"

If PATCH changed a bill only in Python and didn't save it, test_patch_is_saved would fail, because it restarts the app and the old amount comes back. I'd see it as a red test in pytest before anyone's balance went wrong.
