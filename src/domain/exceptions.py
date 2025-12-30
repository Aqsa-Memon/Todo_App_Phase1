"""Domain exceptions for the Todo application.

This module defines the exception hierarchy used throughout the application
for error handling and validation.

References:
- data-model.md § Exception Types
- plan.md § D4: Error Handling Strategy
"""


class TodoAppError(Exception):
    """Base exception for all Todo application errors.

    All custom exceptions in the application inherit from this class,
    allowing for catch-all error handling when needed.
    """
    pass


class ValidationError(TodoAppError):
    """Raised when task data fails validation.

    This exception is raised when:
    - Task title is empty
    - Task title contains only whitespace

    Attributes:
        message: Human-readable error description
    """

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class TaskNotFoundError(TodoAppError):
    """Raised when a task with the specified ID does not exist.

    This exception is raised when operations (get, update, delete, toggle)
    are attempted on a non-existent task ID.

    Attributes:
        task_id: The ID that was not found
    """

    def __init__(self, task_id: int) -> None:
        self.task_id = task_id
        super().__init__(f"No task found with ID {task_id}")
