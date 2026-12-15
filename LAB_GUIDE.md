# Engineering Lab: Course Authoring Guide

How we write a course so it comes out the way Sairam expects. This guide is built from his feedback, starting with Splitwise (easy) steps 1 and 2. It's a living document: **update it after every review round** with what we learned, and note where each lesson came from.

## Start a new session here

1. **Get the repos.** Attach [Sairam-M/splitwise-easy](https://github.com/Sairam-M/splitwise-easy) and clone it. `main` is the course, and `solutions` is `main` plus each step's answer.
2. **Read** this guide, then the project's objectives note (linked in project memory) for the step plan.
3. **Write one step at a time** as its own PR. Sairam reads the rendered step in the PR, and most discussion happens in the project chat. Wait for his reaction before starting the next step.
4. **Test** each step locally in a clean venv: its tests fail on the starting code and pass with the answer on `solutions`. Now and then, check the Mona flow in a fresh template copy (see Authoring workflow).

## Aim

Learners understand *why* things work, not just finish steps. They build a real app the way engineers actually work: reading messy inputs, following a teammate's notes, hitting real failures and fixing them. The tests check what they built, and the experience teaches them why.

## Who this is for

People who know Python basics (variables, loops, functions, lists and dicts) and are learning full-stack engineering for the first time. They aren't expected to know Git, the command line or web frameworks yet.

## Principles

Every rule further down traces back to one of these.

1. **Experience first, then learn.** The learner meets the problem before any explanation: the messy sheet, the crashing tests, the surprising `git status`. Theory is an aid, placed where it answers a question they now have. (Step 2 rework: theory moved after the crash.)
2. **Understand the problem before the solution.** Start from the real situation and its data, and work it by hand before writing code. What they work out by hand comes back later as what their code must reproduce. (Step 1: read the trip sheet before building anything.)
3. **The story carries the lesson.** A story beat should *cause* the concept. If a beat could be cut without losing the lesson, it's decoration, and it'll read as force-fit. (Step 1 first draft: "the story feels irrelevant, might as well be a setup guide". The fix: Arjun's global package is *why* venvs exist.)
4. **Explore like a real teammate.** Learners find things the way people on a team do: open the repo, read the README and setup notes, follow them, and investigate when they break. Don't hand over every answer in the step text. (Step 2: follow Arjun's `SETUP.md`.)
5. **Few objectives per step.** One step, one or two ideas. If a step introduces many things, split it, or make some of them just "commands given" rather than lessons. (Step 1 first draft packed in 8 things: branch, venv, server, tests, install, API body, .gitignore, commit.)
6. **Build on what they know.** Never ask for something before it's introduced, and each step starts from where the last one left off. Go from the browser to the laptop, and from reading to running to building. (Step 1 can't rely on running tests before setup, so it lives in the browser.)
7. **Respect the learner.** Never put words in their mouth: characters can talk to them, but they never have a line of dialogue. Never leave them unsure where they are, so name the exact repo, branch and file. (Step 1 and 2 reviews.)
8. **Check understanding through what they build.** Tests on their code and their choices, not quizzes or prediction files. (Predictions were tried in step 1 and dropped: "doesn't fit".)
9. **Teach what's needed now.** Git commands are given in full, not taught. Tools are recommended, not required. Deeper material waits for the step that needs it.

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

## Tone

- Chats are warm, natural and short, like friends texting. Emoji are fine.
- Theory is plain explanation. Pick conversational or explanatory for each part, whichever reads naturally.
- Plain words, short sentences, concrete numbers (₹1,300, not "some amount").

## Teaching the "why"

Each step targets one kind of "why", and a repo can mix all three:

- **Explain it back:** the learner can put the reasoning in their own words. Every repo ends here.
- **Trade-offs:** why this approach beats the alternatives here, and when it wouldn't.
- **Under the hood:** how the tool or pattern works inside.

The kind isn't shown to learners: it's an author-only HTML comment at the top of the step file. Check it with tests on their code wherever possible. Each repo ends with a copy-paste AI interview self-check prompt, which is ungraded. Add one to a single step only where there's a real need. Hidden DSA, where it fits, is easy problems only (sorting, hashmaps, sets, priority queues), tucked inside a feature request, with no graphs.

## Course format

- A GitHub template repo, run like a GitHub Skills exercise. Each step is `.github/steps/N-step.md` (what learners read) plus `.github/workflows/N-step.yml` (checks on push, posts the next step).
- One step means one push and one check made of test cases. No LLM judge.
- Stack: Python with FastAPI, then React from project 2. pip + venv, and SQLite to begin with.
- Each project is an easy repo and a medium repo, about a week each. The medium one starts where the easy one ends.
- One working branch for the whole course (`trip-app` in Splitwise). Checks run on pushes to any branch except `main` and `solutions`.

## Repository layout

- `README.md` is the course page only: "This is a course, make your own copy first", then the template steps. GitHub's toolkit rewrites it at start and finish.
- `SETUP.md` holds the project's own notes, in a character's voice.
- `data/` holds the real-world data the story starts from.
- `solutions` is the answers branch, used for testing. Learners copy without it.

## Authoring workflow

- To check the Mona flow: make a template copy with "Include all branches" ticked, then create `trip-app` from `solutions`. Delete old copies afterwards.
- Gotchas we've hit:
  - Tick **Template repository** before the first push.
  - No `:` in the exercise title (the toolkit reads it as YAML).
  - The final step's workflow needs `contents: write`.
  - FastAPI's test client now needs `httpx2`, not `httpx`.

## Open questions

- Test file naming: currently `tests/test_step_NN_app.py` plus `_why.py` per step, used but not confirmed.
- Who the first learners are, and at what level.
- Whether this guide moves to a lab-wide repo, since every learner's copy includes it.
