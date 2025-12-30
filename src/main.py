"""Main entry point for the Todo CLI application.

This module contains the main application loop that:
1. Displays welcome message
2. Shows menu options
3. Processes user input
4. Dispatches to appropriate handlers
5. Returns to menu until exit

References:
- plan.md § D3: CLI Control Flow
- spec.md § FR-010, FR-011, FR-012
"""

from src.application.task_service import TaskService
from src.infrastructure.task_repository import TaskRepository
from src.cli import menu, handlers


def main() -> None:
    """Run the Todo CLI application.

    Creates the service infrastructure and runs the main loop
    until the user chooses to exit.

    References:
        - plan.md § D3: CLI Control Flow
    """
    # Initialize infrastructure
    repository = TaskRepository()
    service = TaskService(repository)

    # Display welcome banner once
    menu.display_welcome()

    # Command dispatch dictionary
    command_handlers = {
        "1": lambda: handlers.handle_add_task(service),
        "2": lambda: handlers.handle_view_tasks(service),
        "3": lambda: handlers.handle_update_task(service),
        "4": lambda: handlers.handle_delete_task(service),
        "5": lambda: handlers.handle_mark_complete(service),
        "6": lambda: handlers.handle_mark_incomplete(service),
        "7": handlers.handle_exit,
    }

    # Main loop
    while True:
        menu.display_menu()
        choice = menu.get_user_choice().strip()

        if choice in command_handlers:
            result = command_handlers[choice]()
            if result is handlers.EXIT_SIGNAL:
                break
        else:
            menu.display_invalid_choice()


if __name__ == "__main__":
    main()
