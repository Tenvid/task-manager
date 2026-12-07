---
name: tdd-test-cycle
description: Drives one test through the full TDD cycle (red, green, refactor) for a user story of the task-manager project, stopping for the user's approval after each phase. Use when the user asks to create a test, start the TDD cycle, continue with the next test, or work on an already-defined user story. Requires an existing user story; if there is none, use user-story-generator first.
---

# TDD Test Cycle

Takes **one** test from nothing to refactored, one phase at a time, following `.claude/rules/workflow.md` and `.claude/rules/structure.md`. The user reviews every phase; you never advance to the next phase without explicit approval.

## Golden rules

- **One test at a time**, and one phase at a time. Slower is better than faster.
- **Pair programming**: propose, then stop. The user accepts, denies or requests changes.
- Tests are **unit tests only**, simple, with **Arrange / Act / Assert** structure (mark the three sections with comments).
- **Minimum means minimum.** In green, write the least code that makes the current test pass, even if it looks silly (e.g. testing that a function returns an `A` instance → `return A()`). Later tests force the code to become real.
- All phases are **mandatory**, never skipped.
- Never touch more than the current test and the code it needs.

## Step 0: Preconditions (check before anything else)

1. **Identify the US.** Read the relevant `us.md` (root `us.md` for `temp`, or `doc/<lib>/us.md`). If the user has not named one, ask which. If no US exists, stop and suggest `user-story-generator`.
2. **Lib decision.** The lib is always decided by the user, here. `user-story-generator` only suggests one, even when it already wrote the US in `doc/<lib>/us.md`. The decision is pending when the US has lib id `temp` **or** has no T lines yet (a US written in an existing lib's file has not been confirmed). Do it now with exactly the structure of `templates/lib-decision.md` (in this skill's folder) and **stop for approval** (mandatory breakpoint) before planning T or writing any test. Ask the two rule questions:
   - Is it a completely new feature unrelated to previous code? → new lib.
   - Does it need behaviour changes in more than one lib? → new lib.
   - Otherwise → add to a pre-existing lib.

   Once approved:
   - US with lib id `temp`: when the lib exists, move its US from root `us.md` to `doc/<lib>/us.md` and rename the ids (`US-temp-<n>` → `US-<lib>-<n>`, renumbered consecutively). Its T lines move with it and keep their ids.
   - US already in a lib's file and the user confirms that lib: nothing to move.
   - US already in a lib's file and the user chooses another lib: move it to that lib's `doc/<lib>/us.md` (or to root `us.md` as `temp` if the lib does not exist yet) and renumber its id in the destination file.

3. **Plan the T list.** If the US has no T lines yet in its `us.md`, propose the list now: the behaviours (T) that its tests will verify, in the order you plan to do them, using the format `  - [ ] T-<m>: <behaviour>.` and local ids. Read `templates/t-plan.md` (in this skill's folder) and propose it with exactly that structure. **Stop for the user's approval** and, once approved, write it unchecked under the US. The user can add, remove or reword T at any time; if a need appears while working that is not in the list, ask whether a T has to be added instead of adding it silently.
4. **Pick the T.** Take the first unchecked T of the US. The next test must move it forward in the smallest possible step.
5. **Paths** (mirror rule): `src/<lib>/a.py` ↔ `test/<lib>/test_a.py`. Exceptions: `__init__.py` has no tests; `__main__.py` is tested in `test_main.py`. `src/task_manager` only wires libs and holds no logic, so logic goes in a lib.
6. **Test runner.** Check `pyproject.toml` for how tests run. If no test framework is configured, tell the user and ask before adding one. Do not install anything silently.
7. **Propose the test.** Design the single next test for that T, in the path given by step 5. If a previous test of this US exists, make the new one complement it rather than repeat it. Read `templates/test-proposal.md` (in this skill's folder), propose the test with exactly that structure and **stop for approval** before starting RED.

## Phase 1: RED

1. Write the test (Arrange / Act / Assert) in the mirrored test file.
2. If the test cannot even run because the function/class does not exist, create the **minimal stub** in `src/<lib>/` (empty body, `pass`, or `raise NotImplementedError`) so the failure is about behaviour, not an import error.
3. Run the test and confirm it **fails for the expected reason**. If it fails for the wrong reason, fix that before reporting.
4. **If the test passes with the current code** (the behaviour already exists), a test never seen failing proves nothing. Verify it with a temporary sabotage:
   1. Run it with the real code and keep the `passed` result.
   2. Break the production code **temporarily**, in a realistic way (a plausible bug that this test should catch, e.g. toggling instead of setting a flag).
   3. Run the test and confirm it fails for the expected reason.
   4. Leave the code broken and warn the user. GREEN then consists of restoring the original code.
5. Read `templates/red.md` (in this skill's folder) and report with exactly that structure.
6. **STOP.** Ask for approval to move to green.

## Phase 2: GREEN

1. Implement the **minimum** code that makes this test pass. Nothing for future tests, no generalisation, no extra branches.
2. Run the whole test suite, not just the new test. Everything must pass.
3. Read `templates/green.md` (in this skill's folder) and report with exactly that structure.
4. **STOP.** Ask for approval to move to refactor.

## Phase 3: REFACTOR

1. Study the code touched by this test (and the test itself) for ways to make future development easier: naming, duplication, structure, clarity, typing, docstrings where they add value. Behaviour must not change.
2. Propose the refactors to the user, explaining each benefit briefly. If you honestly find nothing worth changing, say so and explain why; the phase still needs the user's approval. Read `templates/refactor.md` (in this skill's folder) and answer with exactly its "proposal" structure (or its "no changes" variant).
3. After the user agrees on what to apply, apply it and run the full suite again to prove it is still green. Report with exactly the "applied" structure of `templates/refactor.md`.
4. **STOP.** Ask for approval to close the test.

## After the refactor is approved

1. The test is done. **Update the T in the US's `us.md`**: add the test name next to its T, e.g. ``  - [ ] T-<m>: <behaviour>. (`<test_name>`) ``. If the T needs several tests, list them all. If a parametrized test covers several business rules, each rule has its own T pointing to its case (`<test_name>[<case_id>]`). Mark the T `[x]` **only when all the tests of that T have their refactor approved**; if more tests are still needed for it, leave it `[ ]`. Mention the change in your report.
2. Decide whether the **US is now complete** or another test is needed.
   - Another test needed (an unchecked T remains): propose the next one (one only) as in step 0.7, with `templates/test-proposal.md`, and stop. The new cycle starts at RED only after the user approves it.
   - Every T is `[x]`: propose the closure with exactly the structure of `templates/us-closure.md` (in this skill's folder). With the user's confirmation, mark the US `[x]` in its `us.md` and turn the WIP commit into the final one.
3. **STOP** at this breakpoint ("after completing a US") and wait for the user before starting anything new.

## Output style

Every answer at a breakpoint follows its template in `templates/` (lib decision, T plan, test proposal, RED, GREEN, REFACTOR, US closure), with exactly its structure. Keep the content short.
