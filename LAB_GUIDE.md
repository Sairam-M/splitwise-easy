# Lab guide

How we build Engineering Lab courses. It holds only what we've agreed while building, and it changes as we learn: **update it after every review round.** Anything not yet agreed goes under "Open questions" at the end.

_Last updated: 15 Dec 2026, after reviewing Splitwise (easy) steps 1 and 2._

## Course format

- Each course is a GitHub template repository that runs like a GitHub Skills exercise. Learners copy it, Mona opens an issue, and each step is posted there as a comment.
- Each step is two files: `.github/steps/N-step.md` (what learners read) and `.github/workflows/N-step.yml` (checks the step on push, then posts the next one).
- One step means one push and one check made of test cases. No LLM judge.
- Stack: Python with FastAPI, and React from project 2. pip + venv, and SQLite to begin with.
- Each project is split into an easy repo and a medium repo, about a week each. The medium repo starts where the easy one ends.
- Prerequisite: Python basics. Git isn't a learning objective: every git command is written out in full when it's needed.
- Learners work on a single branch for the whole course (`trip-app` in Splitwise). Step checks run on pushes to any branch except `main` and `solutions`.

## Repository layout

- `README.md` is the course page only. It starts with "This is a course, make your own copy first" and the template steps. Project notes never go here, and GitHub's toolkit rewrites it when the course starts and ends.
- `SETUP.md` holds the project's own setup notes, in a character's voice (Arjun's in Splitwise), like docs on a real team.
- `data/` holds the real-world, messy data the story starts from.
- The `solutions` branch is `main` plus each step's answer. It's for testing, and learners copy without it.

## How a step reads

- **The story carries the lesson.** A story beat has to cause the concept, not decorate it. Example: Arjun's globally installed package is *why* venvs exist, so the venv, the missing package and the pin are one lesson.
- **Problem first, then theory.** The learner runs into the problem before the explanation, so the theory answers a question they already have.
- **Interleave, in small pieces.** Story, activity and theory alternate in short sections in the order the learner meets them, not one big theory block up front.
- **Understand the problem before the code.** Start from real, messy data. Numbers learners work out by hand come back later as the values their code must reproduce.
- **Start in the browser.** Step 1 needs no setup: read the data on GitHub, edit in the web editor, commit to a new branch there. Local setup comes in step 2.
- **Be concrete.** Name the exact repo, branch, file and command. "Your copy" is ambiguous, so say "the repository you created from the template, `github.com/<your-username>/<repo-name>`, the same one this issue is in."
- **Cover the edge cases inside the story.** If a learner might not hit the problem (for example, tests pass outside the venv), add a short tip that turns it into the lesson ("No `(.venv)` in your prompt? You're Arjun.").
- **Recommend tools, but don't require them.** VS Code with the Python extension, with official links.
- Hints go in the "Having trouble? 🤷" fold at the end.

## Tone

- Chats between characters are warm, natural and short. Emoji are fine. They should sound like friends, not instructions.
- **The learner never gets a line of dialogue.** Characters may talk to the learner as "you", but we never put words in their mouth.
- Theory is plain explanation. Pick conversational or explanatory for each part, whichever reads naturally.

## Teaching the "why"

Learners should understand *why* things work, not just finish steps. Each step targets one of three kinds of "why", and a repo can mix all three:

- **Explain it back:** the learner can put the reasoning in their own words. Every repo ends with this.
- **Trade-offs:** why this approach beats the alternatives here, and when it wouldn't.
- **Under the hood:** how the tool or pattern works inside.

How we do it:

- The kind of "why" is **not shown to learners.** It's kept as an author-only HTML comment at the top of each step file.
- Check the "why" with tests on the learner's code wherever possible (for example, `.venv` must not be committed). No prediction or quiz files, and no written-explanation files.
- Each repo ends with a copy-paste AI interview self-check prompt, which is ungraded. Add one to a single step only where there's a real need.
- Hidden DSA, where it fits: easy problems only (sorting, hashmaps, sets, priority queues), tucked inside a feature request. No graphs.

## Authoring workflow

- **One PR per step** for review. Sairam reads the rendered step file in the PR, and most discussion happens in the project chat. Merge once it's approved.
- Before pushing a step, test it locally in a clean venv: its tests must fail on the starting code and pass with the `solutions` answer.
- To check the Mona flow, make a fresh template copy with "Include all branches" ticked, then create `trip-app` from `solutions`. Delete old copies afterwards.
- Gotchas we've hit:
  - Tick **Template repository** before the first push, or the course starts in the source repo.
  - No `:` in the exercise title, because the toolkit reads it as YAML.
  - The final step's workflow needs `contents: write`.
  - Step checks skip the template repo itself and the `solutions` branch.
  - FastAPI's test client now needs `httpx2`, not `httpx`.

## Open questions

- Test file naming: each step currently has `tests/test_step_NN_app.py` (the task) and `tests/test_step_NN_why.py` (the "why"). We're using this, but haven't confirmed it.
- Who the first learners are, and at what level.
- Whether this guide should move to a lab-wide repo, since every learner's copy includes it.
