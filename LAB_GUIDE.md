# Engineering Lab: Course Authoring Guide

How we write a course so it comes out the way Sairam expects. This guide is built from his feedback, starting with Splitwise (easy) steps 1 and 2. It's a living document: **update it after every review round**, keeping principles general rather than tied to one step.

## Start a new session here

1. **Get the repos.** Attach [Sairam-M/splitwise-easy](https://github.com/Sairam-M/splitwise-easy) and clone it. `main` is the course, and `solutions` is `main` plus each step's answer.
2. **Read** this guide, then the project's objectives note (linked in project memory) for the step plan.
3. **Write one step at a time** as its own PR. Sairam reads the rendered step in the PR, and most discussion happens in the project chat. Wait for his reaction before starting the next step. His "looks good" approves the content, not a merge: merge only when he says merge (or gives a condition, such as "if the student check goes well, merge it").
4. **Test** each step locally in a clean venv: its tests fail on the starting code and pass with the answer on `solutions`. Now and then, check the Mona flow in a fresh template copy (see Authoring workflow).

## Aim

Learners understand *why* things work, not just finish steps. They build a real app the way engineers actually work: reading messy inputs, following a teammate's notes, hitting real failures and fixing them. The tests check what they built, and the experience teaches them why.

## Who this is for

People who know Python basics (variables, loops, functions, lists and dicts) and are learning full-stack engineering for the first time. They aren't expected to know Git, the command line or web frameworks yet. In public copy this is **Level: Beginner, Python basics required**: someone who has never written Python gets stuck by step 3.

## Principles

Every rule further down traces back to one of these.

1. **Experience first, then learn.** The learner meets the problem before any explanation. Theory is an aid, placed where it answers a question they now have.
2. **Understand the problem before the solution.** Start from the real situation, and work it by hand before writing code. What they work out by hand comes back as what their code must reproduce.
3. **Motivate with a real need.** The story should create a need the learner would genuinely feel, and each story beat should cause the concept it leads to. If a beat could be cut without losing the lesson, or the need feels contrived, it reads as force-fit.
4. **Explore before you build.** Learners meet existing code and tools the way a new teammate would: read, run, poke at it, change something small. Only then are they asked to extend it.
5. **Introduce before use.** Every new concept, term or tool is named and briefly explained the moment the learner first meets it, never used ahead of that.
6. **Build on what they know.** Each step starts where the last one ended, and difficulty grows gradually.
7. **Small steps, few new ideas.** One or two new ideas per step, and short activities. When a step or activity grows, split it. But a step finishes the outcome it set out to achieve, even if that makes it a little bigger.
8. **Put each idea where it lands naturally.** If a concept feels forced in a step, move it to the step where the story needs it.
9. **Respect the learner.** Never put words in their mouth: characters can talk to them, but they never have a line of dialogue. Never leave them unsure where they are, what to do next, or what result to expect.
10. **Check understanding through what they build.** Tests on their code and their choices, not quizzes or prediction files.
11. **Teach only what's needed, with minimal tools.** Give what isn't the lesson (commands, setup) in full. Prefer what's built in, and add a tool only when it teaches something.
12. **Keep the story honest.** Every action the learner takes must make sense inside the story: who does it, where, and why. Every instruction must be something they can actually do in their real setup.
13. **Let the story carry the step.** It's a course, not a list of instructions. The opening sets up stakes the friends feel. Each new idea comes from a problem the learner hits or a question a friend asks, and the step ends with a payoff that goes back to those stakes. The learner writes code themselves wherever they can, instead of pasting whole blocks.
14. **Let the learner pitch in.** Where a step calls for judgment (what to build, how to shape it, which answer fits), the learner tries first, then compares with the friends. What they contribute feeds the result: an idea that's ignored or overwritten teaches them their input doesn't matter.

## Examples: good and bad

Real cases from our reviews, for anyone picking this up. Each one points to a principle above.

| Principle | Bad (what we tried) | Good (what we do now) |
| --- | --- | --- |
| 1. Experience first | Explaining virtual environments before the learner had run anything | The setup tests crash first, *then* "why it works on Arjun's laptop" |
| 2. Problem before solution | Jumping straight into project setup | Reading the messy trip sheet and working out ₹1,300 by hand. The app reproduces it later |
| 3. Real need | A script "counter" that should remember between runs (nobody expects a one-shot script to remember) | Meera: "Can't I just check it myself?" That's a real reason to want a server |
| 3. Story causes the concept | A trip story pasted on top of what was really a setup guide | Arjun's globally installed package *causes* the crash, and the crash teaches venvs |
| 4. Explore before you build | Asking for a new endpoint right after the server first started | Run it, send the same request three ways, read `main.py`, make one small change |
| 5. Introduce before use | An activity that needed query parameters nobody had explained | Query parameters get their own step, before they're needed |
| 5. Introduce before use | uvicorn, FastAPI and the decorator used without a word | Each one explained in a line or two at first contact |
| 7. Small steps | One step with 8 new things (branch, venv, server, tests, install, endpoint, `.gitignore`, commit) | Split into "Read the mess", "Join the project" and "Meet the API" |
| 8. Where it lands | "It forgets on restart" squeezed into the server step | Moved to the database step, where losing data actually hurts |
| 9. Respect the learner | A chat line for the learner: "**You:** Makes sense, I'll use a branch." | Arjun asks, then the explanation follows. The learner never speaks |
| 9. Respect the learner | "On your copy's page" | "The repository you created from the template, `github.com/<your-username>/<repo-name>`, the same one this issue is in" |
| 10. Check through what they build | A `predictions.py` quiz file | Tests on their work: `.venv` isn't committed, their docstring appears in `/docs` |
| 11. Minimal tools | Adding Postman | The built-in `/docs` page, plus one `curl` command to show a request is just a URL |
| 1. Experience first | Theory blocks between activities, so the activity felt like more theory | Each experiment raises a question a friend asks, and the explanation is the answer |
| 12. Story honest | The learner runs "Arjun's script", which only works on Arjun's laptop | Arjun is busy and asks the learner to run it from their own copy |
| 12. Story honest | "Post the numbers back in the chat" (there's no chat to post in) | The friends react to the numbers in the story |
| 1. Experience first | Explaining type hints before the learner had written any code | The learner leaves out type hints, gets a 500 from text arriving as strings, then learns type hints as the fix |
| 5. Introduce before use | "An error that nothing caught", to learners who haven't met exceptions | "Your code crashed, and nothing in it handled that error" |
| 9. Respect the learner | "Try the parasailing too" with no expected answer, and "a message" for a 422 body that is really a list | Every action says what result to expect, and what the output really looks like |
| 12. Story honest | The friends opening links to a server that only runs on the learner's laptop | The learner tries the mistakes the friends *will* make |
| 12. Story honest | "Try it in /docs and see the 422" (the docs page blocks that request before sending it) | Only ask for what the tool really does. Try every instruction before shipping |
| 1. Experience first | Pydantic handed over in the first activity, while the learner came to learn POST | A POST with a query parameter first, then the name visible in the log line and a messy expense URL, then the body, then pydantic |
| 3. Real need | One-line chats ("show it back") as filler before long theory blocks | A need the friends feel (Meera wants a link to just the Goa group, Kabir shares a wrong one) carries every idea, and the step ends with a payoff |
| 3. Real need | A friend asks how the phone will know a group was made, when the 200 and the new id already say so | Present a convention as a convention: "when a POST makes something new, say so: 201" |
| 7. Small steps | One step with POST, body, pydantic, 201, path parameters and 404 (about 8 ideas) | Split into "Make the trip group" and "Show a group" |
| 7. Small steps | 201 moved out of "Make the trip group" to keep it small, so creating a group ended without saying "created" | 201 stays as a short close to the step that creates the group |
| 7. Small steps | PUT vs PATCH added to a step about members, on a group with one field | Moved to editing an expense, where several fields make the difference visible |
| 5. Introduce before use | "Make it answer 201", with the `status_code=` syntax only in the hints, and `group.name` for learners who only know `group["name"]` | New syntax is shown inline the first time it's needed, with a line on how it differs from what they know |
| 13. Story carries the step | Steps 6 and 7 after persona fixes: friends' lines cut for honesty, leaving numbered chores and full code blocks to paste | Stakes up front (Priya's ₹6,000 villa share), a friend's question before each idea, the learner fills in the function, and a payoff on the same stakes |
| 14. Learner pitches in | The friends design the app and the learner copies it down, or the learner drafts rows that the group's table then replaces | The learner adds a wish, lists the things, drafts a contract row per wish, then compares. Each wish maps to a row they wrote |
| 14. Learner pitches in | Rohan asks an open question and Arjun answers it in the next line | A pause asks the learner to pick their answer first (including "or does none fit?"), then Kabir guesses wrong and Arjun corrects him |
| 7. Small steps | A planning step that also wrote stubs, `raise` and 501 for every endpoint | Planning stays design only. Code for an endpoint comes in the step that builds it, and `raise` arrives with the first real error (409) |
| 3. Real need | Kabir asking "how do I know what's built?", when `/docs` already shows it | Every friend's question comes from something they can't already see |
| 14. Learner pitches in | Asking the learner to design a contract from a blank page | A table of wishes and who made them, plus three guiding questions (which thing? adding or looking? does it send data?) |
| 14. Learner pitches in | An AI prompt where the learner pastes their own plan for review | The AI invents a fresh scenario, the learner plans it, and the AI checks one point at a time, then shows its version |
| 10. Check through what they build | Writing the learner's answers into `PLAN.md` in a step that adds no endpoints | `PLAN.md` changes only when a step adds endpoints or features. Decide-first moments are a pause in the text |
| 7. Small steps | Separate "reproduce the bug" and "fix the bug" activities (7 activities in one step) | Reproducing sits inside the bug report that leads into it, and the fix is one activity (4 in total) |
| 9. Respect the learner | A pick-your-answer prompt listing only the codes they'd met, when the answer was a new one | Leave room for the new idea: "or does none of them quite fit?" |
| Confirmed steps | Adding `httpx2` to `requirements.txt` after a student run crashed on it, which deleted step 2's own lesson (the learner adds it) | Fix the student's setup, not the course: a confirmed step changes only after discussing it with Sairam |
| 12. Story honest | Kabir's bug report "Did: … Got: …" on a server he can't reach | The report reads "Try / Expected / I bet you get", so Kabir predicts and the learner runs it |
| 13. Story carries the step | Meera pays after seeing the member list, which settles the rent arc six steps early | She signs off on the list, then raises the stakes: "show me what I *owe*" |
| 7. Small steps | "Record an expense" with about 11 new ideas (validation, filters, PUT, PATCH, helpers) | Split: step 9 records and lists bills safely, step 10 fixes a bill with PUT vs PATCH |
| 12. Story honest | Kabir typing a ₹60,000 bill into the learner's app, and Rohan "adding himself" to a group | Kabir posts the bill in the chat and the learner enters it. Friends predict what *will* happen ("Rohan always pastes a space in front") |
| 10. Check through what they build | Checking only that the learner's own tests pass | Mona puts each of Kabir's bugs back into the app and expects the learner's tests to fail |
| 7. Small steps | A database step that also taught SQL from scratch (about ten new ideas) | An optional SQL playground step before it. Learners who know SQL commit a `skip-sql-basics` file, and its tests show as skipped, which passes |
| 7. Small steps | The learner rewrites every endpoint with raw SQL in the database step | A friend's `db.py` holds one small SQL function per job. The step is about memory vs disk and "the row is the truth", and the SQL is there to read |
| 3. Real need | Opening a database step with a staged "watch it forget" demo, when the learner has retyped the trip after every save for six steps | Name the pain they already have ("you've typed the trip back in more times than anyone should"), then raise the stakes |
| 5. Introduce before use | A rushed SQL step: five commands shown once each in a shell, then a quiz file | Each command gets a generic template, an example on data the learner knows (the trip sheet), queries to write with the expected result to compare, and a playground script that prints results as a table |
| 14. Learner pitches in | After a step that taught SQL, the next step hands over every query ready-made | The learner writes the queries that step already taught (an INSERT, a SELECT of one row, an UPDATE), modelled on finished ones next to them, after looking in the shell at what the database hands back (`Row`, list, `None`) |
| 12. Story honest | A friend says "Pulled your change" before the learner has pushed anything | Before the push, the friend predicts ("When I pull this tonight… bet mine crashes too"). The "pulled it, all there" payoff comes after the push |
| 3. Real need | The theory text says deleting the database would lose the trip | A friend feels it in the chat ("Just delete the file? My ₹6,000 goes with it"), so the need to keep rows comes from the story |
| 14. Learner pitches in | The theory shows the exact command the "Your turn" asks for, so the learner copies it | The theory's example uses a different table or column (`groups`/`currency` while the task is `expenses`/`category`) |
| 10. Check through code | The check only runs the learner's tests, so a step's new test can be left unwritten | Check the test function exists, and put back a bug that only that test can catch (Mona's `bugs_for_step_NN.py`) |
| 5. Introduce before use | A "fill in the gap" code block using `.items()`, `round(x, 2)` and `min(..., key=d.get)` with no word on them | One line under the block for each new piece of Python, and a hint for the error a likely slip gives (`key=left.get()`) |
| 12. Story honest | An explain-back question that says something happened that didn't ("Why did my laptop crash?" when it only nearly did) | Questions match the story exactly ("Why would my laptop have crashed…"), and the friend who asked reacts to the answer after the push |
| 10. Check through code | One bug makes three tests fail, each blaming its own code | Each test first checks what it depends on, and says "fix X first" or names the real cause (the loader's bill count) |
| 9. Respect the learner | A friend quotes the learner's free-text answer word for word ("Read your answers: 'Worked out every time…'") | The friend reacts in their own words to the idea any good answer has ("nothing is saved that can go stale") |
| Tone | Short, cold chats, and a visible "Kind of why" label | Warm, natural chats. The kind of "why" is an author-only comment |
| 11. Only what's needed | A whole step on counting money in paise, so ₹1,000 split three ways adds up exactly | Nobody using a Splitwise cares about a paisa. One `round(x, 2)` where balances are worked out, and no test that brings the cut idea back (no rounding-to-rupees test) |
| 5. Introduce before use | Saying each copy of the app "holds its own database", without saying that a live app has one shared database and that data never syncs between copies (it kept nagging a reader who had worked with a central one) | Say what is shared (the tables, because the code is the same) and what isn't (the rows), then show where the migration number goes on a real project: a pipeline, or a ticket |
| 11. Minimal tools | Swapping the database for JSON file dumps to keep it simple | SQLite with the built-in `sqlite3`. JSON has no schema, so the migration step would have nothing to teach, and every save rewrites the whole file |
| 7. Small steps | One finale with balances, rounding, greedy settle-up, new Python and explain-back (about 8 ideas, ~1,800 words) | Split at the story's natural break ("But who do I send it to?"): step 14 works out balances, step 15 settles up and explains it back |
| 3. Real need | The friends keep asking to use the app on their phones, but the plan has no front end for this app | Every need the story raises gets a payoff, so the plan changed: a Splitwise web app course replaces the medium repo, and the ending teases it honestly ("still not on my phone… coming soon") |
| 9. Respect the learner | The recap and quiz prompt live only on the review page (`x-review.md`), so the reviewer reading the step file couldn't find them | Tell the reviewer which file each piece is in and link it. A piece the learner must see goes where they'll read it |
| Public copy | "Learn how real backends are built" (no auth, deployment, Docker, Postgres or CI, and an engineer would notice) | "Build a real backend", plus an honest level label. Claim only what the course actually teaches |

## Shape of a step

There's no fixed template. Arrange sections in the order the learner experiences them, and keep each one short. A typical flow:

1. **Story:** a short chat that sets up the situation
2. **Activity:** they do something and hit the problem
3. **Story or theory:** a short reaction, then the explanation that answers what just happened
4. **Activity:** they fix it, and see it work
5. Repeat 3–4 if there's a second idea, as with `git status` and then `.gitignore` in step 2
6. **Push,** and Mona checks it
7. **"Having trouble? 🤷"** fold with hints

When a learner might not hit the problem (for example, tests pass outside the venv), add a short tip that turns the edge case into the lesson.

An optional step (like SQL basics for learners who already know SQL) still opens with the story's need, so the learner knows why it matters before they choose. Then say it's optional and how to skip it: commit an empty marker file (`skip-sql-basics`), and the step's tests use `pytest.mark.skipif` on it, so skipping passes.

### Ending a course

The last step and the review page together give the learner:

1. **A payoff on the stakes** set up in step 1 (the trip settled, Priya's rent paid).
2. **A celebration** of what they built, in the friends' words.
3. **An honest gap** that leads into the next course: a friend says what's still missing (it isn't on their phone yet), and the review page says the next course is "coming soon".
4. **A recap of the path:** one line per step, in plain words. The landing page's step list mirrors it, so update both together.
5. **An AI quiz prompt** (see Teaching the "why").

The recap and the quiz prompt live only on the review page (`x-review.md`), not in the last step.

## Tone

- Chats are warm, natural and short, like friends texting. Emoji are fine.
- Theory is plain explanation. Pick conversational or explanatory for each part, whichever reads naturally.
- Plain words, short sentences, concrete numbers (₹1,300, not "some amount").

## Teaching the "why"

Each step targets one kind of "why", and a repo can mix all three:

- **Explain it back:** the learner can put the reasoning in their own words. Every repo ends here.
- **Trade-offs:** why this approach beats the alternatives here, and when it wouldn't.
- **Under the hood:** how the tool or pattern works inside.

The kind isn't shown to learners: it's an author-only HTML comment at the top of the step file. Check it with tests on their code wherever possible. Each repo ends with a copy-paste AI quiz prompt, which is ungraded. It lists every topic the course covered, asks the AI for about 10 mixed questions (multiple choice, short answer, "what happens if…"), each set in a scenario it invents about a *different* app, one at a time with feedback, and ends with a score and what to revise. The learner never pastes their own work in. Add one to a single step only where there's a real need. Hidden DSA, where it fits, is easy problems only (sorting, hashmaps, sets, priority queues), tucked inside a feature request, with no graphs.

## Course format

- A GitHub template repo, run like a GitHub Skills exercise. Each step is `.github/steps/N-step.md` (what learners read) plus `.github/workflows/N-step.yml` (checks on push, posts the next step).
- One step means one push and one check made of test cases. No LLM judge.
- Stack: Python with FastAPI, then React from project 2. pip + venv, and SQLite to begin with.
- Each repo is about a week (15 steps at 1–2 a day). The next repo starts where the last one ended, and follows where the story points. For Splitwise, the API course is followed by a Splitwise web app course on the same API, which replaced the planned medium repo.
- One working branch for the whole course (`trip-app` in Splitwise). Checks run on pushes to any branch except `main` and `solutions`.

## Repository layout

- `README.md` is the course page only: "This is a course, make your own copy first", then the template steps. GitHub's toolkit rewrites it at start and finish.
- `SETUP.md` holds the project's own notes, in a character's voice.
- `data/` holds the real-world data the story starts from.
- `solutions` is the answers branch, used for testing. Learners copy without it.
- `.github/steps/x-review.md` is the review page Mona posts after the last step: celebration, recap, quiz prompt, what's next.
- `docs/` is the public landing page (GitHub Pages from `main` `/docs`). A new course is a new card on it.

## Authoring workflow

**No changes to confirmed steps without discussion.** Once Sairam has confirmed a step, any change to it, its tests or the files it depends on goes to him first, even a fix a persona asks for. A later step's PR may only touch an earlier step after he agrees.

### Review loop for each step

1. **Draft** the step and its tests.
2. **Writer and designer reviews, then Sairam's review,** repeated as often as needed.
    - The **writer** checks story consistency and plot holes, using principles 12 and 13. It also gives a verdict: does the step read like a course or like an instruction list?
    - When fixing a finding, keep the story. If friends react to the learner's screen, turn the reaction into a prediction or a question. Don't delete it.
    - The **instructional designer** checks that the step builds block by block on what the learner already knows, with the right mix and placement of hands-on work and theory. It uses principles 1 to 8.
    - Fold in what's real, and tell Sairam what changed and what was ignored.
3. **Student, once, when the step looks good.** The student is blind: it gets only what a learner gets (the step text and a fresh template copy), never this guide or `solutions`. It runs every command and reports:
    - Where it got stuck executing.
    - Where it struggled to follow a concept, or couldn't tell what the step wanted.
    - What it thinks the step taught, which we compare with the step's objective.
   - Set the student up with the learner's real state: a copy of the repo with the previous steps' answers in, and the step text kept outside it. Tell it up front anything earlier steps had it install or change (for example, `pip install httpx2` from step 2), then let it proceed. With no GUI, it uses `curl -i` for the browser and a log file for the server's terminal.
4. **One fix round** after the student's report. A story or structure problem goes back to step 2, not a quick patch.

- **Report each PR plainly:** what it teaches, what changed in confirmed steps (ideally nothing), and anything deleted. A student-run suggestion for a confirmed step is offered, not applied: Sairam may take some (the `405` hint) and turn down others (a line explaining `30000.0`).
- **When the plan changes** (steps split, dropped or added, or a repo replaced), update the objectives doc, the workflow titles (`gen_workflows.py`), the review page's recap and the landing page in the same round.

- To check the Mona flow: make a template copy with "Include all branches" ticked, then create `trip-app` from `solutions`. Delete old copies afterwards.
- Gotchas we've hit:
  - Tick **Template repository** before the first push.
  - No `:` in the exercise title (the toolkit reads it as YAML).
  - The final step's workflow needs `contents: write`.
  - FastAPI's test client now needs `httpx2`, not `httpx`.

## Open questions

- Test file naming: currently `tests/test_step_NN_app.py` plus `_why.py` per step, used but not confirmed.
- Whether this guide moves to a lab-wide repo, since every learner's copy includes it.
