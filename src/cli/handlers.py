"""Command handlers for the CLI.

This module contains handler functions that process user commands,
interact with the service layer, and display results.

References:
- plan.md § Menu Options Mapping
- plan.md § D4: Error Handling Strategy
"""

from src.application.task_service import TaskService
from src.domain.exceptions import ValidationError, TaskNotFoundError
from src.cli import menu, formatters


# Sentinel value for exit signal
EXIT_SIGNAL = object()


def handle_add_task(service: TaskService) -> None:
    """Handle the 'Add Task' command.

    Prompts for title, creates task via service, displays result.

    Args:
        service: The task service to use

    References:
        - spec.md § US1
        - plan.md § Menu Options Mapping
    """
    title = menu.get_task_title()

    try:
        task = service.add_task(title)
        print(formatters.format_task_added(task))
    except ValidationError as e:
        print(formatters.format_error(e.message))


def handle_view_tasks(service: TaskService) -> None:
    """Handle the 'View All Tasks' command.

    Retrieves all tasks and displays them in a formatted table.

    Args:
        service: The task service to use

    References:
        - spec.md § US2
        - plan.md § Task Display Format
    """
    tasks = service.get_all_tasks()

    if not tasks:
        print(formatters.format_empty_list())
    else:
        print(formatters.format_task_list(tasks))


def handle_exit() -> object:
    """Handle the 'Exit' command.

    Displays goodbye message and returns exit signal.

    Returns:
        EXIT_SIGNAL to indicate application should terminate

    References:
        - spec.md § US6
    """
    menu.display_goodbye()
    return EXIT_SIGNAL


def handle_mark_complete(service: TaskService) -> None:
    """Handle the 'Mark Task Complete' command.

    Prompts for task ID and marks it as complete.

    Args:
        service: The task service to use

    References:
        - spec.md § US3
    """
    task_id = menu.get_task_id("Enter task ID to mark complete: ")

    if task_id is None:
        menu.display_invalid_id()
        return

    # Check if task list is empty
    if not service.get_all_tasks():
        print(formatters.format_empty_list())
        return

    try:
        task = service.get_task(task_id)
        if task.is_completed:
            print(f"Task #{task_id} is already complete.")
            return

        updated = service.toggle_completion(task_id)
        print(formatters.format_task_completed(updated))
    except TaskNotFoundError:
        print(formatters.format_task_not_found(task_id))


def handle_mark_incomplete(service: TaskService) -> None:
    """Handle the 'Mark Task Incomplete' command.

    Prompts for task ID and marks it as incomplete.

    Args:
        service: The task service to use

    References:
        - spec.md § US3
    """
    task_id = menu.get_task_id("Enter task ID to mark incomplete: ")

    if task_id is None:
        menu.display_invalid_id()
        return

    # Check if task list is empty
    if not service.get_all_tasks():
        print(formatters.format_empty_list())
        return

    try:
        task = service.get_task(task_id)
        if not task.is_completed:
            print(f"Task #{task_id} is already incomplete.")
            return

        updated = service.toggle_completion(task_id)
        print(formatters.format_task_incompleted(updated))
    except TaskNotFoundError:
        print(formatters.format_task_not_found(task_id))


def handle_update_task(service: TaskService) -> None:
    """Handle the 'Update Task' command.

    Prompts for task ID and new title, updates the task.

    Args:
        service: The task service to use

    References:
        - spec.md § US4
    """
    task_id = menu.get_task_id("Enter task ID to update: ")

    if task_id is None:
        menu.display_invalid_id()
        return

    # Check if task list is empty
    if not service.get_all_tasks():
        print(formatters.format_empty_list())
        return

    try:
        # Verify task exists first
        service.get_task(task_id)

        new_title = menu.get_task_title()
        updated = service.update_task(task_id, new_title)
        print(formatters.format_task_updated(updated))
    except TaskNotFoundError:
        print(formatters.format_task_not_found(task_id))
    except ValidationError as e:
        print(formatters.format_error(e.message))


def handle_delete_task(service: TaskService) -> None:
    """Handle the 'Delete Task' command.

    Prompts for task ID and deletes the task.

    Args:
        service: The task service to use

    References:
        - spec.md § US5
    """
    task_id = menu.get_task_id("Enter task ID to delete: ")

    if task_id is None:
        menu.display_invalid_id()
        return

    # Check if task list is empty
    if not service.get_all_tasks():
        print(formatters.format_empty_list())
        return

    try:
        service.delete_task(task_id)
        print(formatters.format_task_deleted(task_id))
    except TaskNotFoundError:
        print(formatters.format_task_not_found(task_id))
