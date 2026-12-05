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
2. **Lib decision.** If the US has lib id `temp`, the new-lib-vs-existing-lib decision is still pending. Do it now and **stop for approval** (mandatory breakpoint) before writing any test. Ask the two rule questions:
   - Is it a completely new feature unrelated to previous code? → new lib.
   - Does it need behaviour changes in more than one lib? → new lib.
   - Otherwise → add to a pre-existing lib.

   Once approved and the lib exists, move its US from root `us.md` to `doc/<lib>/us.md` and rename the ids (`US-temp-<n>` → `US-<lib>-<n>`, renumbered consecutively). Its T lines move with it and keep their ids.

3. **Plan the T list.** If the US has no T lines yet in its `us.md`, propose the list now: the behaviours (T) that its tests will verify, in the order you plan to do them, using the format `  - [ ] T-<m>: <behaviour>.` and local ids. **Stop for the user's approval** and, once approved, write it unchecked under the US. The user can add, remove or reword T at any time; if a need appears while working that is not in the list, ask whether a T has to be added instead of adding it silently.
4. **Pick the test.** Choose the single next test that moves the US forward in the smallest possible step, taken from the first unchecked T. Say in one sentence which T and what behaviour it checks. If a previous test of this US exists, make the new one complement it rather than repeat it.
5. **Paths** (mirror rule): `src/<lib>/a.py` ↔ `test/<lib>/test_a.py`. Exceptions: `__init__.py` has no tests; `__main__.py` is tested in `test_main.py`. `src/task_manager` only wires libs and holds no logic, so logic goes in a lib.
6. **Test runner.** Check `pyproject.toml` for how tests run. If no test framework is configured, tell the user and ask before adding one. Do not install anything silently.

## Phase 1: RED

1. Write the test (Arrange / Act / Assert) in the mirrored test file.
2. If the test cannot even run because the function/class does not exist, create the **minimal stub** in `src/<lib>/` (empty body, `pass`, or `raise NotImplementedError`) so the failure is about behaviour, not an import error.
3. Run the test and confirm it **fails for the expected reason**. Show the failure output.
4. Report: the test, any stub created, the command run, and why the failure is the expected one. If it fails for the wrong reason, fix that before reporting.
5. **STOP.** Ask for approval to move to green.

## Phase 2: GREEN

1. Implement the **minimum** code that makes this test pass. Nothing for future tests, no generalisation, no extra branches.
2. Run the whole test suite, not just the new test. Everything must pass.
3. Report: the change made, the output showing green, and a note if you deliberately kept something naive because no test forces more yet.
4. **STOP.** Ask for approval to move to refactor.

## Phase 3: REFACTOR

1. Study the code touched by this test (and the test itself) for ways to make future development easier: naming, duplication, structure, clarity, typing, docstrings where they add value. Behaviour must not change.
2. Propose the refactors to the user, explaining each benefit briefly. If you honestly find nothing worth changing, say so and explain why; the phase still needs the user's approval.
3. After the user agrees on what to apply, apply it and run the full suite again to prove it is still green.
4. **STOP.** Ask for approval to close the test.

## After the refactor is approved

1. The test is done. **Update the T in the US's `us.md`**: add the test name next to its T, e.g. ``  - [ ] T-<m>: <behaviour>. (`<test_name>`) ``. If the T needs several tests, list them all. If a parametrized test covers several business rules, each rule has its own T pointing to its case (`<test_name>[<case_id>]`). Mark the T `[x]` **only when all the tests of that T have their refactor approved**; if more tests are still needed for it, leave it `[ ]`. Mention the change in your report.
2. Ask the user whether the **US is now complete** or whether another test is needed.
   - Another test needed: propose the next one (one only) and start a new cycle at RED.
   - US complete: with the user's confirmation, mark it `[x]` in its `us.md`.
3. **STOP** at this breakpoint ("after completing a US") and wait for the user before starting anything new.

## Output style

Keep each phase report short: what changed, the command and result, and a closing question asking for approval to continue. Always state clearly which phase you are in and which phase comes next.
