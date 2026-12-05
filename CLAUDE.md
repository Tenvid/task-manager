# Task manager

This project is the backend for a task manager application (like trello or jira).

This project has been made using Claude Code, and in order to improve the quality of the code given by Claude, there are some rules and skills defined depending on the needs:

- Project structure: `.claude/rules/structure.md`
- Project workflow: `.claude/rules/workflow.md`
- Agent wants to commit changes: `.claude/rules/commits.md`
- Agent needs to generate user stories: `.claude/skills/user-story-generator`
- Agent wants to start implementing tests: `.claude/skills/tdd-test-cycle`
- Agent needs to record an architecture decision: `.claude/skills/adr-generator`
