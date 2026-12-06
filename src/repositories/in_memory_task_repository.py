import unicodedata
from dataclasses import replace

from repositories.task_repository import TaskRepository
from tasks.task import Task


class InMemoryTaskRepository(TaskRepository):
    def __init__(self) -> None:
        self._last_id = 0
        self._tasks: dict[int, Task] = {}

    def save(self, task: Task) -> Task:
        if task.id is None:
            return self._add(task)
        return self._replace(task)

    def _add(self, task: Task) -> Task:
        self._last_id += 1
        saved_task = replace(task, id=self._last_id)
        self._tasks[self._last_id] = saved_task
        return saved_task

    def _replace(self, task: Task) -> Task:
        if task.id not in self._tasks:
            raise KeyError(task.id)
        self._tasks[task.id] = task
        return task

    def get(self, task_id: int) -> Task | None:
        return self._tasks.get(task_id)

    def get_all(self) -> list[Task]:
        return list(self._tasks.values())

    def delete(self, task_id: int) -> None:
        del self._tasks[task_id]

    def search(self, query: str) -> list[Task]:
        return [task for task in self.get_all() if _title_matches(task.title, query)]


def _title_matches(title: str, query: str) -> bool:
    # Each whitespace-separated term is checked on its own, so terms can come
    # in any order and may match the same letters of the title.
    return all(_contains_in_order(title, term) for term in query.split())


def _contains_in_order(title: str, term: str) -> bool:
    # Title is converted into an iterator so each letter can only be checked once
    remaining = iter(_normalize(title))
    return all(char in remaining for char in _normalize(term))


def _normalize(text: str) -> str:
    folded = text.casefold()
    normalized = unicodedata.normalize("NFC", folded)
    parts_without_enye = normalized.split("ñ")
    return "ñ".join(_strip_accents(part) for part in parts_without_enye)


def _strip_accents(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text)
    return "".join(char for char in decomposed if not unicodedata.combining(char))
