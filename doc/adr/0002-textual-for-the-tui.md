# ADR-0002: Textual for the TUI

- **Status:** Accepted
- **Date:** 2026-12-06
- **Related:** US-tui-1

## Context

- Users need a text interface to create, edit, search and delete their tasks. It lives in a new lib, `tui`, which uses `tasks` and `repositories` without changing them.
- Until now the project had no runtime dependencies, and all its tests are synchronous unit tests.
- The search (US-repositories-4) is fuzzy and fzf-like, so it suits an interface that filters the list as the user types.

## Decision

The TUI is built with **Textual** (`textual==8.2.8`), as a full-screen application. Textual was chosen because:

- It gives a real TUI, with screens and widgets, instead of a series of questions and answers between the program and the user.
- It is cross-platform (Linux, macOS and Windows) without needing other dependencies.
- Its API is friendly: apps are built from widget classes, CSS-like styles and key bindings.

Its tests drive the app with Textual's `App.run_test()` pilot, which is asynchronous. They run with `pytest-asyncio==1.5.0` in `asyncio_mode = "auto"`, so `async def` tests need no marker:

```python
async def test_example():
    app = App()  # the TUI's textual.app.App subclass
    async with app.run_test() as pilot:
        await pilot.press("enter")
```

## Alternatives considered

- **Standard library prompt loop (`input`/`print`).** Rejected. It needs no dependencies and its tests would be plain unit tests with injected input and output, but it is a series of questions and answers rather than a real TUI, so it cannot, for example, show a list that is filtered while typing.
- **`curses`.** Rejected. It gives a full-screen interface, but it is not cross-platform without extra dependencies (the standard library does not ship it on Windows), its API is low level, and it is hard to test without a real terminal.

## Consequences

- The TUI gets ready-made widgets (lists, inputs, key bindings) and can show live search results.
- `textual` is the project's first runtime dependency, and `pytest-asyncio` is added to the dev group.
- TUI tests are asynchronous and run the whole app through the pilot, so they are closer to integration tests than the rest of the suite. This is accepted for `tui`; the other libs keep synchronous unit tests.
- Logic that does not need the screen (e.g. turning a validation error into a message) can still be kept in plain functions with synchronous unit tests.
