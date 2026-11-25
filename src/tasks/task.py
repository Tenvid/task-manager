from dataclasses import dataclass


@dataclass
class Task:
    id: int | None
    title: str

    def __post_init__(self) -> None:
        title = self.title.strip()
        if not title:
            raise ValueError
        self.title = title


def create_task(title: str | None) -> Task:
    if title is None:
        raise TypeError
    return Task(id=None, title=title)
