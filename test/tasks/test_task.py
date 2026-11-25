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
