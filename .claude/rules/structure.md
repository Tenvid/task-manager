# Project Structure

Main project files and folders

- `src`: contains source code
- `src/task_manager`: main module. Calls other libraries and only wires them. It does not contain its own logic.
- `src/task_manager/\_\_main\_\_.py`: App entrypoint. It has to be as simple as possible
- `src/<lib>`: the libs of the project containing the business logic.
- `test`: folder for project tests. Its folder structure **must be** a mirror of src
  e.g: if we have src/my_lib1/a.py, we need test/my_lib1/test_a.py. It should work in reverse, so if we have `test/my_lib1/test_a.py`, we will need `src/my_lib1/a.py`.

  There are exceptions to this rule, `__init__.py` won't have tests. `__main__.py` will have tests, but its file will be called test_main.py. Exceptions apply in both directions.

- `CLAUDE.md`: Agent main source of truth. It will guide the agent in order to know what tools it should use for a task
- `pyproject.toml`: Project config
- `.claude`: Agent tools (rules, agents and skills)
- `doc/`: Contains documentation related to development:
  - User stories for each lib, in a folder per lib. E.g: `doc/<lib>/us.md`
  - Architecture decision records in `doc/adr/`. E.g: `doc/adr/0001-immutable-domain-objects.md`
- `us.md`: File that contains user stories that have not been assigned to a lib. It should stay empty between features, if a user story appears on it, it means that there is something that has not been finished

## Tree

```

└── task-manager/
    ├── .claude/
    │   ├── agents/
    │   ├── rules/
    │   └── skills/
    ├── doc/
    │   └── adr/
    ├── src/
    │   └── task_manager/
    │       ├── __main__.py
    │       └── __init__.py
    ├── test/
    │   └── task_manager/
    ├── CLAUDE.md
    ├── pyproject.toml
    └── us.md

```
