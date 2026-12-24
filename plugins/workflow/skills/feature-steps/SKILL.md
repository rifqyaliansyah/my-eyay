---
name: feature-steps
description: Staged way of working for building a feature or a large fix across separate sessions, tracked in a temporary _tasks/<feature>/ folder (a plan file plus stepN_done.md files). Start it only when the user explicitly invokes it (/workflow:feature-steps, or asks for the staged/tahapan workflow). Once a _tasks/<feature>/ folder exists, also use it whenever the user asks to work on, continue, test, fix or finish a step/tahap of that feature (e.g. "kerjakan tahap 2 login", "step 3 checkout", "lanjut fitur login"), even in a new session and without naming the skill.
---

# Feature Steps

The user builds features in stages, one stage per session. A long session drifts: the model forgets earlier decisions, invents what was done, or wanders into other parts of the code. Splitting the work into small, tested stages, and writing down what each finished stage actually did, means every new session can read a few short files and know exactly where things stand instead of guessing.

Everything lives in a temporary folder at the project root:

```
_tasks/
└── login/                 ← one folder per feature or large fix (kebab-case)
    ├── login.md           ← the plan: research, decisions, list of steps
    ├── step1_done.md      ← written only after the user says step 1 passed testing
    └── step2_done.md
```

The done files are the source of truth for what is finished. A step without a done file is not finished, whatever the code looks like.

## Language

Ask questions, write the plan and done files, and report in the language the user used when invoking the skill (Indonesian → Indonesian, English → English).

## Which phase are you in?

Check `_tasks/` first.

- **No folder for this feature** → the user is starting it: go to *Phase 1 — Plan*. Only do this when the user explicitly asked for this workflow. Don't create a `_tasks` plan on your own for an ordinary request.
- **Folder exists, plan not yet approved** → continue planning: show the plan and ask for approval.
- **Folder exists, user names a step** → *Phase 2 — Work on a step*.
- **User says a step passed testing** → *Phase 3 — Record the step*.
- **User asks to continue without naming a step** → the next step is the lowest number without a done file. Confirm it in one line, then work on it.
- **Several feature folders and the request is ambiguous** → ask which feature.

## Phase 1 — Plan (no code changes yet)

1. **Set up the folder.** Create `_tasks/<feature>/` with a kebab-case name taken from the feature (ask if the name isn't obvious). Make sure `_tasks/` is in `.gitignore`; add the line if it's missing and mention that you did.
2. **Read the project.** Look at the stack, folder structure and existing patterns relevant to the feature (how forms, routes, auth or state are done now), so the steps fit the codebase instead of a generic tutorial.
3. **Ask before planning, in one round:**
   - **Standard features**: list what similar features usually include that the user didn't mention (for login: password hashing, rate limiting failed attempts, forgot password, "remember me", logout). The user picks which go in this feature. Don't add any silently.
   - **Research**: ask whether to research first (best practices, security guidance, library choice). Don't search the web until the user says yes.
   - **Expectations** (only when the feature is risky: sign-in, permissions, saved data, scores, payments, or anything timed): ask the user for at least two lines of "when ... it should ..." in their own words, rough is fine. This is the part they learn from, so ask before showing yours. If they don't know, give one example, write the rest yourself and move on; never turn it into a quiz.
   - **Competitors**: ask whether to compare how other apps do this feature, and which ones. If the user doesn't know, propose 2–4 candidates and let them confirm before you look.
4. **Research** only if approved, then summarise what you learned in the plan, with source links.
5. **Complete the expectations** of a risky feature. Keep the user's lines and add what they missed, marked as added: wrong input, not signed in, someone else's data, pressing twice, a connection that drops, a second device, a phone, a browser that translates the page. Include what can go wrong without showing on the screen, such as an answer that was never saved or private data sent to the browser. Leave out the ones that can't happen in this feature. When you show the plan, name the one added line that matters most and say why in a sentence.
6. **Write `<feature>.md`** using the template below and show it to the user. Wait for their approval. When they approve, set `Status: approved` at the top. No code is written until this happens, because a wrong plan costs more to undo than to fix on paper.

### Sizing steps
Each step should be finishable in one session and end with something the user can test by hand: a page that opens, a form that submits, a redirect that happens. If a step can't be tested manually, merge it with the step that makes it visible. Order steps so each builds on finished ones.

### Plan template

```markdown
# <Feature name>
Status: draft | approved

## Goal
One or two sentences on what the user will be able to do.

## Scope
- In: ...
- Out (not in this feature): ...

## Research          ← only if research was done
- Finding — [source](url)

## Competitors       ← only if compared
- App: how they do it, what's worth copying or avoiding

## Expectations     ← only if the feature is risky
| When | It should | From | Step |
|---|---|---|---|
| ... | ... | user / added | 2 |

## Decisions
- Chosen approach and why (e.g. "session in httpOnly cookie, not localStorage")

## Steps
### Step 1 — <short name>
- What: ...
- Done when: <what the user can test by hand>
### Step 2 — ...
```

## Phase 2 — Work on a step

1. **Read first**: the plan and every existing `stepN_done.md`. Earlier decisions in those files are binding. If one of them looks wrong now, say so and ask before changing it, instead of quietly doing it differently.
2. **Earlier step not done?** If the user asks for step N and any step before it has no done file, say which one and ask whether to go ahead anyway. Don't decide for them.
3. **Do only this step.** Change only what the step needs. No refactors, renames, dependency upgrades or "while I'm here" fixes elsewhere. If you discover something outside the step that needs doing, note it in your report and leave it.
4. **Check your own work before reporting.** Run whatever the project has: build, type-check, lint, tests, or start the app and hit the route. For every expectation that belongs to this step, make it happen, as an automated test where the project has them, and look at the result, not only at the code. If you couldn't run something, say so plainly rather than implying it works. Don't leave debris from checking: stop servers you started, delete throwaway files, and if checking needed something that stays (installed `node_modules`, a new lock file), mention it in the report. Test data that holds secrets, such as password hashes or tokens, belongs outside git: suggest adding it to `.gitignore`.
5. **Report** in this format, then ask the user to test and tell you the result:

```markdown
## Step N — <name>: ready to test

### What changed
- path/to/file (new | changed): what and why
- Pages affected: /login, /dashboard

### How to test
1. Run `...`
2. Open http://localhost:3000/login
3. Enter the test account below → expect: redirected to /dashboard
4. Enter a wrong password → expect: "Email atau password salah"

### Test data
- Email: test@example.com · Password: Test12345  (test-only account, created by seed/script X)

### Proof          ← only if the step has expectations
| When | It should | Result |
|---|---|---|
| ... | ... | passed / failed / not run, and what showed it |

### Worth knowing
One idea behind this step, in one or two plain sentences with an everyday comparison.

### Not done / issues
- ...
```

   Never call a step safe or finished while an expectation failed or was not run: say which one.

   Provide test data the user can actually use: create test-only accounts or records through the project's seed, fixtures or a small script, and say how they were created. Never use real people's data or real credentials.

6. **Do not write the done file yet.** The step isn't finished until the user has tested it.

## Phase 3 — Record the step

- **User says it passed** → write `stepN_done.md` with the template below. Keep it short and factual: it exists for a future session that knows nothing else.
- **User reports a problem** → fix it within the same step, report again in the same format, and wait. No done file until they confirm.
- **User wants to change the plan** → update `<feature>.md` (note what changed and why under Decisions). Never edit done files of finished steps; they record what actually happened.

### Done-file template

```markdown
# Step N — <name>: DONE

## What changed
- path/to/file (new | changed): what

## Key decisions
- Choices a later session must not undo (library, storage, naming, patterns)

## Tests that passed
Test data: ...
1. ...

## Notes for next steps
- What's deliberately unfinished, known issues, things to remember
```

## Phase 4 — Feature complete

When every step in the plan has a done file:

1. Give a final summary: every file changed across all steps, and one end-to-end manual test that walks through the whole feature with the test data.
2. If the feature is risky and goes to real users, list what to settle before the release: how to go back to the old version, who gets it first (a small group, not everyone), and what to watch in the first hour. Don't release it yourself unless the user asks.
3. Ask whether to delete `_tasks/<feature>/`. Delete it only after the user says yes.
