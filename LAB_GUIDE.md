# Engineering Lab: Course Authoring Guide

How we write a course so it comes out the way Sairam expects. This guide is built from his feedback, starting with Splitwise (easy) steps 1 and 2. It's a living document: **update it after every review round**, keeping principles general rather than tied to one step.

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

1. **Experience first, then learn.** The learner meets the problem before any explanation. Theory is an aid, placed where it answers a question they now have.
2. **Understand the problem before the solution.** Start from the real situation, and work it by hand before writing code. What they work out by hand comes back as what their code must reproduce.
3. **Motivate with a real need.** The story should create a need the learner would genuinely feel, and each story beat should cause the concept it leads to. If a beat could be cut without losing the lesson, or the need feels contrived, it reads as force-fit.
4. **Explore before you build.** Learners meet existing code and tools the way a new teammate would: read, run, poke at it, change something small. Only then are they asked to extend it.
5. **Introduce before use.** Every new concept, term or tool is named and briefly explained the moment the learner first meets it, never used ahead of that.
6. **Build on what they know.** Each step starts where the last one ended, and difficulty grows gradually.
7. **Small steps, few new ideas.** One or two new ideas per step, and short activities. When a step or activity grows, split it.
8. **Put each idea where it lands naturally.** If a concept feels forced in a step, move it to the step where the story needs it.
9. **Respect the learner.** Never put words in their mouth: characters can talk to them, but they never have a line of dialogue. Never leave them unsure where they are or what to do next.
10. **Check understanding through what they build.** Tests on their code and their choices, not quizzes or prediction files.
11. **Teach only what's needed, with minimal tools.** Give what isn't the lesson (commands, setup) in full. Prefer what's built in, and add a tool only when it teaches something.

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
