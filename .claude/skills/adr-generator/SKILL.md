---
name: adr-generator
description: Writes and records a single Architecture Decision Record (ADR) for the task-manager project in `doc/adr/`. Use when the user asks to write, create, record or document an ADR or an architectural/design decision, or to supersede or deprecate an existing one. Does NOT write tests or code.
---

# ADR Generator

Records **one** architecture decision at a time in `doc/adr/` and stops for review. An ADR explains *why* the project works a certain way, so a future reader (human or agent) does not reopen a decision without knowing what was weighed.

## When an ADR is worth writing

A decision deserves an ADR when it:

- Affects more than the current test or user story (e.g. a rule all domain objects follow).
- Was chosen among real alternatives after a discussion with the user.
- Would be hard or costly to reverse, or would surprise a newcomer reading the code.

Small choices local to one test (a variable name, a helper) do not need one.

**Only write an ADR when the user asks.** If a decision like the above comes up during the TDD workflow, you may suggest recording it in one sentence. Do not write it without approval.

## Procedure

1. **Gather the decision.** Base it on what was actually discussed with the user: the problem, the option chosen, the options rejected and why. If something essential is missing (e.g. why an alternative was rejected), ask one short question instead of inventing it.
2. **Check existing ADRs.** Read `doc/adr/`. If the new decision repeats one, tell the user. If it replaces one, see *Superseding an ADR*.
3. **Pick the number and file name** (see *File naming*).
4. **Write the ADR** using the template below. Keep it brief: it records a decision, it is not a design document.
5. **STOP.** Show the user the file path and a short summary of each section, and ask for review. Do not continue with other work until it is approved.

## File naming

- Location: `doc/adr/`. Create the folder if it does not exist.
- File name: `NNNN-<kebab-case-title>.md`
  - `NNNN`: next consecutive number, 4 digits, zero-padded, starting at `0001`. Never reuse a number, even if an ADR was deprecated.
  - `<kebab-case-title>`: short title of the decision, lowercase, words joined by `-`.
- Example: `doc/adr/0001-immutable-domain-objects.md`

## Template

Written in English, like the rest of `doc/`.

````markdown
# ADR-NNNN: <Title of the decision>

- **Status:** <Proposed | Accepted | Deprecated | Superseded by ADR-XXXX>
- **Date:** <YYYY-MM-DD>
- **Related:** <US-<lib>-<n>, ADR-XXXX… or "None">

## Context

<The problem or forces that made a decision necessary. Facts about the
current code, not the solution. Short bullets are fine.>

## Decision

<What was decided, stated as a rule ("Domain objects are immutable").
Include a minimal code example only if it makes the rule clearer.>

## Alternatives considered

- **<Alternative>.** <Why it was rejected.>

## Consequences

- <What becomes easier or guaranteed.>
- <What becomes harder or the cost accepted.>
- <Pending work the decision implies, with the US it belongs to if known.>
````

Section rules:

- **Title**: the decision itself, not the problem ("Immutable domain objects", not "Task mutability problem").
- **Status**: `Accepted` when the user approved the decision in conversation. `Proposed` when it is still under discussion.
- **Date**: the day the ADR is written.
- **Related**: the US where the decision came up, and any ADR it depends on or supersedes.
- **Alternatives considered**: always at least one. If there truly was no alternative, it probably does not need an ADR.
- **Consequences**: include the negative ones too. If the decision is not implemented yet, say so explicitly as a pending item.

## Superseding an ADR

ADRs are not rewritten once accepted. When a decision changes:

1. Write a new ADR with the new decision, with `Related:` pointing to the old one.
2. In the old ADR, change only its status to `Superseded by ADR-NNNN`. Leave the rest untouched.

To retire a decision without replacing it, set the status to `Deprecated` and add one line under *Consequences* explaining why.

## Commits

An ADR goes in the same commit as the work it relates to (e.g. the commit of its US), following `.claude/rules/commits.md`. An ADR with no related work gets its own `docs(adr): …` commit.

## Output to the user

Keep it brief:

1. The file path written.
2. One line per section summarising its content.
3. A closing question asking for review (accept / deny / change).
