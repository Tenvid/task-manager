from repositories.in_memory_task_repository import InMemoryTaskRepository
from tui.app import TaskManagerApp


def main() -> None:
    TaskManagerApp(InMemoryTaskRepository()).run()


if __name__ == "__main__":
    main()
