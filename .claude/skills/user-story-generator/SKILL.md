---
name: user-story-generator
description: Generates and records a single user story (US) for the task-manager project, following the project's TDD workflow. Use when the user asks to define, propose, add or write a user story, or when starting a new feature/step and no US exists for it yet. Does NOT write tests or code.
---

# User Story Generator

Defines **one** user story at a time, stores it in the right `us.md` file and stops for review. This skill is the first step of the TDD workflow described in `.claude/rules/workflow.md`; tests and implementation come later and are NOT part of this skill.

## What a user story is

A short sentence that reflects what gives value to the project, written from the point of view of a user.

Rules:

- **Short**: one sentence.
- **Specific**: one single behaviour or capability. If it needs "and", split it.
- **Non-redundant**: it must not repeat or overlap an existing US.
- **Valuable**: describes what the user gets, not how it is implemented.

Good: `As a user I want to have a button that opens the login pane.`
Bad: `As a user I want a button, a login pane and a session handler.` (not specific)

## Procedure

1. **Understand the request.** If the feature is ambiguous, ask the user one short clarifying question before writing anything.
2. **Find where the US belongs.**
   - Read `us.md` at the project root and every existing `doc/<lib>/us.md`.
   - The file depends on the lib you will suggest (step 6); the user confirms or changes it later, in `tdd-test-cycle`.
   - If the suggested lib exists, the US goes to `doc/<lib>/us.md` with that lib's id.
   - If the suggested lib does not exist yet, the US goes to the root `us.md` with lib id `temp`.
3. **Check for redundancy.** Compare against all existing US. If the new one overlaps, tell the user instead of adding it.
4. **Propose exactly one US.** Never batch several US, even if the feature obviously needs more. Mention that more can follow after this one.
5. **Write it to the file** (after proposing it, in the same turn) using the format below, as an unchecked item.
6. **Suggest a lib.** Say which lib you think the US belongs to (an existing one or a new one) and why, using the two questions of `.claude/rules/workflow.md`. It is only a suggestion: the decision is the user's and is taken later, in `tdd-test-cycle`.
7. **STOP.** This is a mandatory breakpoint ("after defining a US"). Wait for the user to accept, deny or request changes. Do not write tests, do not decide the lib, do not write code.

## File format

Every US is one line in a markdown list, unchecked when created:

```
- [ ] US-<lib>-<n>: As a <role> I want <capability> so that <value>.
```

- `<lib>`: the lib id the US belongs to, or `temp` if it has no lib yet.
- `<n>`: next consecutive number within that file (start at 1; never reuse a number).
- The `so that <value>` part is optional; include it only if it adds information.
- Mark `[x]` only when the US is fully completed (tests green and refactored), and only when the user confirms it.
- Separate each US (with its T lines) from the previous one with a blank line.
- A new US is written **without** T lines. The indented sub-list of tasks (`  - [ ] T-<m>: <behaviour>.`) is the test plan of the US: `tdd-test-cycle` proposes it, after the lib decision, and writes it once the user approves. Never write T lines from this skill.

Examples:

```
- [ ] US-temp-1: As a user I want to add a task with a title so that I can keep track of what I have to do.
- [ ] US-tasks-2: As a user I want to mark a task as done.
```

## File locations

| Situation | File | Lib id |
|---|---|---|
| Lib does not exist yet | `us.md` (project root) | `temp` |
| Lib exists | `doc/<lib>/us.md` | the lib name |

- Create `doc/<lib>/` and its `us.md` if the lib exists but the file does not.
- The root `us.md` should stay empty between features. A US left there means something is unfinished.

## Moving US when a lib is created

When a lib is created (this happens later, after the new-lib-vs-existing-lib decision):

1. Move its US from root `us.md` to `doc/<lib>/us.md`.
2. Remove them from root `us.md`.
3. Rename ids from `US-temp-<n>` to `US-<lib>-<n>`, renumbering so the numbers are consecutive within the lib file. Any T lines under a US move with it and keep their ids (they are local to the US).

Only do this when asked or when the lib has just been created in the current step.

## Output to the user

Read `templates/us-proposal.md` (in this skill's folder) and answer with exactly that structure.

Do not continue to the next workflow step (lib decision, tests, code) until the user explicitly approves the US.
