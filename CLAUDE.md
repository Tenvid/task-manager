# Task manager

This project is the backend for a task manager application (like trello or jira).

This project has been made using Claude Code, and in order to improve the quality of the code given by Claude, there are some rules and skills defined depending on the needs:

- Project structure: `.claude/rules/structure.md`
- Project workflow: `.claude/rules/workflow.md`
- Agent wants to commit changes: `.claude/rules/commits.md`
- Agent needs to generate user stories: `.claude/skills/user-story-generator`
- Agent wants to start implementing tests: `.claude/skills/tdd-test-cycle`
- Agent needs to record an architecture decision: `.claude/skills/adr-generator`

## Requirements

- Python version: Pinned in `.python-version`
- Setup environment with `uv sync`
- `make` installed

## Commands

- `make check`: full check
- `make test`: run all tests
- `make fix`: apply fixes for code format and lint
- `uv run pytest <path>::<test>`: run one test

## When is a change completed

- GREEN/REFACTOR: `make check` ends with no errors
- RED: `make check` fails in the new test for the expected reason. Linting and format should pass.

## When is a US closed

- Only when user confirms it (`.claude/rules/workflow.md`)
