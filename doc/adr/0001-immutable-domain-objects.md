# ADR-0001: Immutable domain objects

- **Status:** Accepted
- **Date:** 2026-12-05
- **Related:** US-repositories-1

## Context

`Task` is a mutable dataclass. That causes two problems:

- Its title is validated only when the task is built (`__post_init__`). Assigning to it afterwards (`task.title = "   "`) skips validation.
- The in-memory repository returns the same objects it stores. Anyone holding a task returned by `save`, `get` or `get_all` can change the stored task without saving it again.

## Decision

Domain objects are **immutable**: they are declared as `@dataclass(frozen=True)`. A change creates a new instance with `dataclasses.replace`:

```python
task = replace(task, title="Buy bread")
```

`replace` runs `__post_init__` again, so every new instance is validated.

## Alternatives considered

- **Properties with validating setters.** Rejected. A dataclass needs a separate private field and a property for each validated attribute. Repositories would also still have to return defensive copies from every method.

## Consequences

- A domain object cannot be built or changed into an invalid state.
- Sharing instances is safe. Repositories don't need defensive copies, and what is stored changes only when it is saved.
- Changing an object means replacing it (`x = replace(x, ...)`) instead of assigning to it.
- Updating a stored task needs its own repository behaviour: `save` currently always assigns a new id. It is left for a future user story.
- Pending: `Task` is not frozen yet. That is done in its own user story in the `tasks` lib.
