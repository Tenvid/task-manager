from dataclasses import FrozenInstanceError, asdict, fields

import pytest

from tasks.task import Task, create_task


def test_create_task_returns_a_task():
    # Arrange
    title = "Buy milk"

    # Act
    task = create_task(title)

    # Assert
    assert isinstance(task, Task)


def test_create_task_keeps_the_given_title():
    # Arrange
    title = "Buy milk"

    # Act
    task = create_task(title)

    # Assert
    assert task.title == title


@pytest.mark.parametrize("title", ["", "   "], ids=["empty", "blank"])
def test_task_with_invalid_title_raises_value_error(title):
    # Act / Assert
    with pytest.raises(ValueError):
        Task(0, title)


def test_task_trims_surrounding_whitespace_from_title():
    # Arrange
    title = "  Buy milk  "

    # Act
    task = Task(0, title)

    # Assert
    assert task.title == "Buy milk"


def test_create_task_has_no_id_until_it_is_saved():
    # Arrange
    title = "Buy milk"

    # Act
    task = create_task(title)

    # Assert
    assert task.id is None


def test_create_task_with_none_title_raises_type_error():
    # Arrange
    title = None

    # Act / Assert
    with pytest.raises(TypeError):
        create_task(title)


@pytest.mark.parametrize("field", [f.name for f in fields(Task)])
def test_task_cannot_be_modified_once_built(field):
    # Arrange
    task = Task(1, "Buy milk")

    # Act / Assert
    with pytest.raises(FrozenInstanceError):
        setattr(task, field, getattr(task, field))


def test_create_task_is_not_completed():
    # Arrange
    title = "Buy milk"

    # Act
    task = create_task(title)

    # Assert
    assert task.completed is False


@pytest.mark.parametrize(
    "completed", [False, True], ids=["not_completed", "already_completed"]
)
def test_complete_returns_a_completed_task(completed):
    # Arrange
    task = Task(1, "Buy milk", completed=completed)

    # Act
    completed_task = task.complete()

    # Assert
    assert completed_task.completed is True


def test_complete_keeps_the_other_fields_of_the_task():
    # Arrange
    task = Task(1, "Buy milk")

    # Act
    completed_task = task.complete()

    # Assert
    assert asdict(completed_task) == asdict(task) | {"completed": True}


def test_complete_does_not_modify_the_original_task():
    # Arrange
    task = Task(1, "Buy milk")
    original_fields = asdict(task)

    # Act
    task.complete()

    # Assert
    assert asdict(task) == original_fields


@pytest.mark.parametrize(
    "completed", [True, False], ids=["completed", "not_completed"]
)
def test_uncomplete_returns_a_not_completed_task(completed):
    # Arrange
    task = Task(1, "Buy milk", completed=completed)

    # Act
    uncompleted_task = task.uncomplete()

    # Assert
    assert uncompleted_task.completed is False


def test_uncomplete_keeps_the_other_fields_of_the_task():
    # Arrange
    task = Task(1, "Buy milk", completed=True)

    # Act
    uncompleted_task = task.uncomplete()

    # Assert
    assert asdict(uncompleted_task) == asdict(task) | {"completed": False}


def test_uncomplete_does_not_modify_the_original_task():
    # Arrange
    task = Task(1, "Buy milk", completed=True)
    original_fields = asdict(task)

    # Act
    task.uncomplete()

    # Assert
    assert asdict(task) == original_fields
