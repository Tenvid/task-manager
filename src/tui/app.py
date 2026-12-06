from typing import ClassVar

from textual.app import App, ComposeResult
from textual.binding import Binding, BindingType
from textual.screen import Screen
from textual.widgets import DataTable, Static

from repositories.task_repository import TaskRepository


class StartScreen(Screen):
    BINDINGS: ClassVar[list[BindingType]] = [
        Binding(key="l", action="open_task_list", description="List"),
    ]

    def __init__(self, repository: TaskRepository) -> None:
        super().__init__()
        self._repository = repository

    def compose(self) -> ComposeResult:
        yield Static("l  List", id="list-option")
        yield Static("q  Quit", id="quit-option")

    def action_open_task_list(self) -> None:
        self.app.push_screen(TaskListScreen(self._repository))


class TaskTable(DataTable):
    # The arrow keys come from DataTable; these add the vim ones
    BINDINGS: ClassVar[list[BindingType]] = [
        Binding(key="j", action="cursor_down", show=False),
        Binding(key="k", action="cursor_up", show=False),
    ]


class TaskListScreen(Screen):
    BINDINGS: ClassVar[list[BindingType]] = [
        Binding(key="escape", action="app.pop_screen", description="Back"),
    ]

    def __init__(self, repository: TaskRepository) -> None:
        super().__init__()
        self._repository = repository

    def compose(self) -> ComposeResult:
        tasks = self._repository.get_all()
        table = TaskTable(id="task-list", cursor_type="row")
        table.add_columns("ID", "Title")
        for task in tasks:
            table.add_row(task.id, task.title)
        yield table
        if not tasks:
            yield Static("No tasks", id="no-tasks")


class TaskManagerApp(App):
    BINDINGS: ClassVar[list[BindingType]] = [
        Binding(key="q", action="quit", description="Quit"),
    ]

    def __init__(self, repository: TaskRepository) -> None:
        super().__init__()
        self._repository = repository

    def get_default_screen(self) -> Screen:
        return StartScreen(self._repository)
