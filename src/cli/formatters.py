"""Output formatters for the CLI.

This module provides functions to format task data and messages
for display in the terminal.

References:
- plan.md § Task Display Format
- plan.md § Error Messages
"""

from src.domain.task import Task


def format_task_added(task: Task) -> str:
    """Format a success message for task creation.

    Args:
        task: The newly created task

    Returns:
        Success message with task ID

    References:
        - spec.md § US1 - Acceptance Scenario 1
    """
    return f"Task added successfully! (ID: {task.id})"


def format_task_list(tasks: list[Task], max_title_length: int = 50) -> str:
    """Format tasks as a table for display.

    Args:
        tasks: List of tasks to display
        max_title_length: Maximum title length before truncation

    Returns:
        Formatted table string with ID, Status, and Title columns

    References:
        - plan.md § Task Display Format
        - spec.md § US2
    """
    # Header
    lines = [
        "",
        f"{'ID':<6}{'Status':<12}{'Title'}",
        f"{'----':<6}{'----------':<12}{'-' * max_title_length}",
    ]

    # Task rows
    for task in tasks:
        status = "[x]" if task.is_completed else "[ ]"
        title = _truncate_title(task.title, max_title_length)
        lines.append(f"{task.id:<6}{status:<12}{title}")

    lines.append("")  # Blank line at end
    return "\n".join(lines)


def _truncate_title(title: str, max_length: int) -> str:
    """Truncate title with ellipsis if too long.

    Args:
        title: The title to potentially truncate
        max_length: Maximum length including ellipsis

    Returns:
        Truncated title with '...' if needed, or original title
    """
    if len(title) <= max_length:
        return title
    return title[: max_length - 3] + "..."


def format_empty_list() -> str:
    """Format message for empty task list.

    Returns:
        Friendly message indicating no tasks exist

    References:
        - plan.md § Error Messages
        - spec.md § US2 - Acceptance Scenario 2
    """
    return "No tasks found. Add a task to get started!"


def format_error(message: str) -> str:
    """Format a generic error message.

    Args:
        message: The error description

    Returns:
        Formatted error message with 'Error:' prefix
    """
    return f"Error: {message}"


def format_task_completed(task: Task) -> str:
    """Format success message for task completion.

    Args:
        task: The task that was marked complete

    Returns:
        Success message confirming completion
    """
    return f"Task #{task.id} marked as complete!"


def format_task_incompleted(task: Task) -> str:
    """Format success message for task marked incomplete.

    Args:
        task: The task that was marked incomplete

    Returns:
        Success message confirming incompletion
    """
    return f"Task #{task.id} marked as incomplete!"


def format_task_not_found(task_id: int) -> str:
    """Format error message for task not found.

    Args:
        task_id: The ID that was not found

    Returns:
        Error message indicating task not found

    References:
        - plan.md § Error Messages
    """
    return f"Error: No task found with ID {task_id}."


def format_task_updated(task: Task) -> str:
    """Format success message for task update.

    Args:
        task: The task that was updated

    Returns:
        Success message confirming update
    """
    return f"Task #{task.id} updated successfully!"


def format_task_deleted(task_id: int) -> str:
    """Format success message for task deletion.

    Args:
        task_id: The ID of the deleted task

    Returns:
        Success message confirming deletion
    """
    return f"Task #{task_id} deleted successfully!"
