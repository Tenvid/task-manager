import task_manager.__main__ as entrypoint
from repositories.in_memory_task_repository import InMemoryTaskRepository


def test_main_runs_the_tui_with_an_empty_in_memory_repository(monkeypatch):
    # Arrange
    started = []

    class FakeApp:
        def __init__(self, repository):
            self.repository = repository

        def run(self):
            started.append(self.repository)

    monkeypatch.setattr(entrypoint, "TaskManagerApp", FakeApp)

    # Act
    entrypoint.main()

    # Assert
    assert len(started) == 1
    assert isinstance(started[0], InMemoryTaskRepository)
    assert started[0].get_all() == []
