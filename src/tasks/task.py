from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Task:
    id: int | None
    title: str
    completed: bool = False

    def __post_init__(self) -> None:
        title = self.title.strip()
        if not title:
            raise ValueError
        # Task is frozen: bypass it once to store the normalised title.
        object.__setattr__(self, "title", title)

    def complete(self) -> Task:
        return replace(self, completed=True)

    def uncomplete(self) -> Task:
        return replace(self, completed=False)


def create_task(title: str | None) -> Task:
    if title is None:
        raise TypeError
    return Task(id=None, title=title)
