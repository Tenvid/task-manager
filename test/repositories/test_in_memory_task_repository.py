from repositories.in_memory_task_repository import InMemoryTaskRepository
from repositories.task_repository import TaskRepository


def test_in_memory_task_repository_is_a_task_repository():
    # Act
    repository = InMemoryTaskRepository()

    # Assert
    assert isinstance(repository, TaskRepository)
