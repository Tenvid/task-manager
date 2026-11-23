from dataclasses import dataclass
from itertools import count

_ids = count()


@dataclass
class Task:
    id: int
    title: str


def _validate_title(title: str) -> None:
    if not title:
        raise ValueError


def create_task(title: str | None) -> Task:
    if title is None:
        raise TypeError
    title = title.strip()
    _validate_title(title)
    return Task(next(_ids), title)
