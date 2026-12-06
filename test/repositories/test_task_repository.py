from dataclasses import replace

import pytest

from repositories.in_memory_task_repository import InMemoryTaskRepository
from repositories.task_repository import TaskRepository
from tasks.task import create_task


@pytest.fixture(params=[InMemoryTaskRepository], ids=["in_memory"])
def repository(request):
    return request.param()


def test_task_repository_cannot_be_instantiated():
    # Act / Assert
    with pytest.raises(TypeError):
        TaskRepository()


def test_save_assigns_an_id_to_the_task(repository):
    # Arrange
    task = create_task("Buy milk")

    # Act
    saved_task = repository.save(task)

    # Assert
    assert saved_task.id is not None


def test_each_saved_task_gets_a_different_id(repository):
    # Arrange
    first_task = create_task("Buy milk")
    second_task = create_task("Buy bread")

    # Act
    first_saved_task = repository.save(first_task)
    second_saved_task = repository.save(second_task)

    # Assert
    assert first_saved_task.id != second_saved_task.id


def test_saved_task_can_be_found_by_its_id(repository):
    # Arrange
    task = create_task("Buy milk")
    saved_task = repository.save(task)

    # Act
    found_task = repository.get(saved_task.id)

    # Assert
    assert found_task == replace(task, id=saved_task.id)


def test_get_returns_none_for_an_id_that_was_never_saved(repository):
    # Arrange
    unknown_id = 1

    # Act
    found_task = repository.get(unknown_id)

    # Assert
    assert found_task is None


def test_get_all_returns_saved_tasks_in_the_order_they_were_saved(repository):
    # Arrange
    first_saved_task = repository.save(create_task("Buy milk"))
    second_saved_task = repository.save(create_task("Buy bread"))

    # Act
    tasks = repository.get_all()

    # Assert
    assert tasks == [first_saved_task, second_saved_task]


def test_save_does_not_modify_the_given_task(repository):
    # Arrange
    task = create_task("Buy milk")
    task_before_saving = replace(task)

    # Act
    repository.save(task)

    # Assert
    assert task == task_before_saving


def test_save_keeps_the_id_of_an_already_saved_task(repository):
    # Arrange
    saved_task = repository.save(create_task("Buy milk"))
    changed_task = replace(saved_task, title="Buy bread")

    # Act
    resaved_task = repository.save(changed_task)

    # Assert
    assert resaved_task.id == saved_task.id


def test_saved_change_can_be_found_by_its_id(repository):
    # Arrange
    saved_task = repository.save(create_task("Buy milk"))
    changed_task = replace(saved_task, title="Buy bread")
    repository.save(changed_task)

    # Act
    found_task = repository.get(saved_task.id)

    # Assert
    assert found_task == changed_task


def test_saving_a_change_keeps_the_task_in_its_original_position(repository):
    # Arrange
    first_saved_task = repository.save(create_task("Buy milk"))
    second_saved_task = repository.save(create_task("Buy bread"))
    changed_task = replace(first_saved_task, title="Buy eggs")
    repository.save(changed_task)

    # Act
    tasks = repository.get_all()

    # Assert
    assert tasks == [changed_task, second_saved_task]


def test_save_rejects_a_task_whose_id_was_never_saved(repository):
    # Arrange
    unknown_id = 1
    task = replace(create_task("Buy milk"), id=unknown_id)

    # Act / Assert
    with pytest.raises(KeyError):
        repository.save(task)


def test_deleted_task_can_no_longer_be_found_by_its_id(repository):
    # Arrange
    saved_task = repository.save(create_task("Buy milk"))

    # Act
    repository.delete(saved_task.id)

    # Assert
    assert repository.get(saved_task.id) is None


def test_get_all_returns_the_remaining_tasks_in_order_after_a_delete(repository):
    # Arrange
    first_saved_task = repository.save(create_task("Buy milk"))
    second_saved_task = repository.save(create_task("Buy bread"))
    third_saved_task = repository.save(create_task("Buy eggs"))
    repository.delete(second_saved_task.id)

    # Act
    tasks = repository.get_all()

    # Assert
    assert tasks == [first_saved_task, third_saved_task]


def test_delete_rejects_an_id_that_was_never_saved(repository):
    # Arrange
    unknown_id = 1

    # Act / Assert
    with pytest.raises(KeyError):
        repository.delete(unknown_id)


def test_delete_rejects_an_id_that_was_already_deleted(repository):
    # Arrange
    saved_task = repository.save(create_task("Buy milk"))
    repository.delete(saved_task.id)

    # Act / Assert
    with pytest.raises(KeyError):
        repository.delete(saved_task.id)


def test_save_does_not_reuse_the_id_of_a_deleted_task(repository):
    # Arrange
    deleted_task = repository.save(create_task("Buy milk"))
    repository.delete(deleted_task.id)

    # Act
    new_task = repository.save(create_task("Buy bread"))

    # Assert
    assert new_task.id != deleted_task.id
