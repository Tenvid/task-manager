from typing import ClassVar

from textual.app import App, ComposeResult
from textual.binding import Binding, BindingType
from textual.containers import Vertical
from textual.screen import ModalScreen, Screen
from textual.widgets import DataTable, Input, Static

from repositories.task_repository import TaskRepository
from tasks.task import Task, create_task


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

    def add_task(self, task: Task) -> None:
        self.add_row(task.id, task.title)


class TaskListScreen(Screen):
    BINDINGS: ClassVar[list[BindingType]] = [
        Binding(key="escape", action="app.pop_screen", description="Back"),
        Binding(key="n", action="new_task", description="New"),
    ]

    def __init__(self, repository: TaskRepository) -> None:
        super().__init__()
        self._repository = repository

    def compose(self) -> ComposeResult:
        tasks = self._repository.get_all()
        table = TaskTable(id="task-list", cursor_type="row")
        table.add_columns("ID", "Title")
        for task in tasks:
            table.add_task(task)
        yield table
        if not tasks:
            yield Static("No tasks. Press n to create one.", id="no-tasks")

    def action_new_task(self) -> None:
        self.app.push_screen(TaskFormScreen(), self._save_task)

    def _save_task(self, task: Task | None) -> None:
        # The form is dismissed with None when it is cancelled
        if task is None:
            return
        saved_task = self._repository.save(task)
        table = self.query_one("#task-list", TaskTable)
        table.add_task(saved_task)
        self.query("#no-tasks").remove()
        table.move_cursor(row=table.row_count - 1)


class TaskFormScreen(ModalScreen[Task]):
    BINDINGS: ClassVar[list[BindingType]] = [
        Binding(key="escape", action="dismiss", description="Cancel"),
    ]

    def compose(self) -> ComposeResult:
        with Vertical(id="task-form"):
            yield Input(id="task-id", disabled=True)
            yield Input(id="task-title")
            yield Static(id="title-error")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        try:
            task = create_task(event.value)
        except ValueError:
            self.query_one("#title-error", Static).update("Title cannot be empty")
            return
        self.dismiss(task)


class TaskManagerApp(App):
    BINDINGS: ClassVar[list[BindingType]] = [
        Binding(key="q", action="quit", description="Quit"),
    ]

    def __init__(self, repository: TaskRepository) -> None:
        super().__init__()
        self._repository = repository

    def get_default_screen(self) -> Screen:
        return StartScreen(self._repository)
