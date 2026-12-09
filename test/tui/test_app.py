import pytest
from textual.widgets import DataTable, Input, Static

from repositories.in_memory_task_repository import InMemoryTaskRepository
from tasks.task import create_task
from tui.app import TaskManagerApp


def repository_with_tasks(*titles: str) -> InMemoryTaskRepository:
    repository = InMemoryTaskRepository()
    for title in titles:
        repository.save(create_task(title))
    return repository


@pytest.mark.parametrize(
    ("option_id", "text"),
    [("list-option", "l  List"), ("quit-option", "q  Quit")],
    ids=["list", "quit"],
)
async def test_start_screen_shows_each_option_with_its_key(option_id, text):
    # Arrange
    app = TaskManagerApp(InMemoryTaskRepository())

    # Act
    async with app.run_test():
        option = app.screen.query_one(f"#{option_id}", Static)

        # Assert
        assert str(option.render()) == text


async def test_pressing_q_on_the_start_screen_closes_the_app():
    # Arrange
    app = TaskManagerApp(InMemoryTaskRepository())

    async with app.run_test() as pilot:
        # Act
        await pilot.press("q")

        # Assert
        assert not app.is_running


async def test_pressing_l_on_the_start_screen_opens_the_task_list():
    # Arrange
    app = TaskManagerApp(InMemoryTaskRepository())

    async with app.run_test() as pilot:
        # Act
        await pilot.press("l")

        # Assert
        assert not app.screen.query("#list-option")
        assert app.screen.query_one("#task-list", DataTable)


async def test_task_list_shows_id_and_title_of_saved_tasks_in_order():
    # Arrange
    app = TaskManagerApp(repository_with_tasks("Buy milk", "Walk the dog"))

    async with app.run_test() as pilot:
        # Act
        await pilot.press("l")

        # Assert
        table = app.screen.query_one("#task-list", DataTable)
        rows = [table.get_row_at(index) for index in range(table.row_count)]
        assert rows == [[1, "Buy milk"], [2, "Walk the dog"]]


async def test_task_list_shows_a_message_when_there_are_no_tasks():
    # Arrange
    app = TaskManagerApp(InMemoryTaskRepository())

    async with app.run_test() as pilot:
        # Act
        await pilot.press("l")

        # Assert
        message = app.screen.query_one("#no-tasks", Static)
        assert str(message.render()) == "No tasks. Press n to create one."


async def test_task_list_hides_the_no_tasks_message_when_there_are_tasks():
    # Arrange
    app = TaskManagerApp(repository_with_tasks("Buy milk"))

    async with app.run_test() as pilot:
        # Act
        await pilot.press("l")

        # Assert
        assert not app.screen.query("#no-tasks")


async def test_task_list_selects_the_first_task_when_it_opens():
    # Arrange
    app = TaskManagerApp(repository_with_tasks("Buy milk", "Walk the dog"))

    async with app.run_test() as pilot:
        # Act
        await pilot.press("l")

        # Assert
        table = app.screen.query_one("#task-list", DataTable)
        assert table.cursor_type == "row"
        assert table.cursor_row == 0


@pytest.mark.parametrize("key", ["down", "j"])
async def test_task_list_selects_the_next_task_with_key(key):
    # Arrange
    app = TaskManagerApp(repository_with_tasks("Buy milk", "Walk the dog"))

    async with app.run_test() as pilot:
        await pilot.press("l")

        # Act
        await pilot.press(key)

        # Assert
        table = app.screen.query_one("#task-list", DataTable)
        assert table.cursor_row == 1


@pytest.mark.parametrize("key", ["up", "k"])
async def test_task_list_selects_the_previous_task_with_key(key):
    # Arrange
    app = TaskManagerApp(repository_with_tasks("Buy milk", "Walk the dog"))

    async with app.run_test() as pilot:
        await pilot.press("l")
        table = app.screen.query_one("#task-list", DataTable)
        table.move_cursor(row=1)

        # Act
        await pilot.press(key)

        # Assert
        assert table.cursor_row == 0


async def test_pressing_esc_on_the_task_list_goes_back_to_the_start_screen():
    # Arrange
    app = TaskManagerApp(InMemoryTaskRepository())

    async with app.run_test() as pilot:
        await pilot.press("l")

        # Act
        await pilot.press("escape")

        # Assert
        assert not app.screen.query("#task-list")
        assert app.screen.query_one("#list-option", Static)


async def test_pressing_n_on_the_task_list_opens_the_new_task_form():
    # Arrange
    app = TaskManagerApp(InMemoryTaskRepository())

    async with app.run_test() as pilot:
        await pilot.press("l")

        # Act
        await pilot.press("n")

        # Assert
        assert not app.screen.query("#task-list")
        assert app.screen.query("#task-form")


async def test_new_task_form_shows_an_empty_id_field_that_cannot_be_edited():
    # Arrange
    app = TaskManagerApp(InMemoryTaskRepository())

    async with app.run_test() as pilot:
        await pilot.press("l")

        # Act
        await pilot.press("n")

        # Assert
        assert app.screen.query("#task-id")
        id_field = app.screen.query_one("#task-id", Input)
        assert id_field.value == ""
        assert id_field.disabled


async def test_new_task_form_shows_an_empty_title_field_with_the_focus():
    # Arrange
    app = TaskManagerApp(InMemoryTaskRepository())

    async with app.run_test() as pilot:
        await pilot.press("l")

        # Act
        await pilot.press("n")

        # Assert
        assert app.screen.query("#task-title")
        title_field = app.screen.query_one("#task-title", Input)
        assert title_field.value == ""
        assert app.focused is title_field


async def test_pressing_enter_on_the_form_saves_the_task_and_goes_back_to_the_list():
    # Arrange
    repository = InMemoryTaskRepository()
    app = TaskManagerApp(repository)

    async with app.run_test() as pilot:
        await pilot.press("l")
        await pilot.press("n")
        await pilot.press(*"Buy milk")

        # Act
        await pilot.press("enter")

        # Assert
        assert [task.title for task in repository.get_all()] == ["Buy milk"]
        assert not app.screen.query("#task-form")
        assert app.screen.query("#task-list")


async def test_task_list_shows_the_new_task_at_the_end_after_saving_it():
    # Arrange
    app = TaskManagerApp(repository_with_tasks("Buy milk"))

    async with app.run_test() as pilot:
        await pilot.press("l")
        await pilot.press("n")
        await pilot.press(*"Walk the dog")

        # Act
        await pilot.press("enter")

        # Assert
        table = app.screen.query_one("#task-list", DataTable)
        rows = [table.get_row_at(index) for index in range(table.row_count)]
        assert rows == [[1, "Buy milk"], [2, "Walk the dog"]]


async def test_task_list_hides_the_no_tasks_message_after_creating_the_first_task():
    # Arrange
    app = TaskManagerApp(InMemoryTaskRepository())

    async with app.run_test() as pilot:
        await pilot.press("l")
        await pilot.press("n")
        await pilot.press(*"Buy milk")

        # Act
        await pilot.press("enter")

        # Assert
        assert not app.screen.query("#no-tasks")


@pytest.mark.parametrize("title", ["", "   "], ids=["empty", "blank"])
async def test_saving_the_form_with_an_empty_title_shows_an_error_and_saves_nothing(
    title,
):
    # Arrange
    repository = InMemoryTaskRepository()
    app = TaskManagerApp(repository)

    async with app.run_test() as pilot:
        await pilot.press("l")
        await pilot.press("n")
        await pilot.press(*title)

        # Act
        await pilot.press("enter")

        # Assert
        assert app.screen.query("#title-error")
        error = app.screen.query_one("#title-error", Static)
        assert str(error.render()) == "Title cannot be empty"
        assert app.screen.query("#task-form")
        assert repository.get_all() == []


async def test_pressing_esc_on_the_form_goes_back_to_the_list_without_saving():
    # Arrange
    repository = InMemoryTaskRepository()
    app = TaskManagerApp(repository)

    async with app.run_test() as pilot:
        await pilot.press("l")
        await pilot.press("n")
        await pilot.press(*"Buy milk")

        # Act
        await pilot.press("escape")

        # Assert
        assert not app.screen.query("#task-form")
        assert app.screen.query("#task-list")
        assert repository.get_all() == []


async def test_task_list_selects_the_new_task_after_saving_it():
    # Arrange
    app = TaskManagerApp(repository_with_tasks("Buy milk"))

    async with app.run_test() as pilot:
        await pilot.press("l")
        await pilot.press("n")
        await pilot.press(*"Walk the dog")

        # Act
        await pilot.press("enter")

        # Assert
        table = app.screen.query_one("#task-list", DataTable)
        assert table.cursor_row == 1
