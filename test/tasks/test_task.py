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


def test_create_task_has_an_integer_id():
    # Arrange
    title = "Buy milk"

    # Act
    task = create_task(title)

    # Assert
    assert isinstance(task.id, int)


def test_create_task_gives_different_ids_to_different_tasks():
    # Arrange
    first_title = "Buy milk"
    second_title = "Walk the dog"

    # Act
    first_task = create_task(first_title)
    second_task = create_task(second_title)

    # Assert
    assert first_task.id != second_task.id


@pytest.mark.parametrize("title", ["", "   "], ids=["empty", "blank"])
def test_create_task_with_invalid_title_raises_value_error(title):
    # Act / Assert
    with pytest.raises(ValueError):
        create_task(title)


def test_create_task_trims_surrounding_whitespace_from_title():
    # Arrange
    title = "  Buy milk  "

    # Act
    task = create_task(title)

    # Assert
    assert task.title == "Buy milk"


def test_create_task_with_none_title_raises_type_error():
    # Arrange
    title = None

    # Act / Assert
    with pytest.raises(TypeError):
        create_task(title)
