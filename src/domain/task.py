"""Task entity for the Todo application.

This module defines the core Task entity with its fields, validation,
and state transition methods.

References:
- data-model.md § Task Entity
- plan.md § Component Interfaces - Task Entity
- spec.md § Key Entities
"""

from dataclasses import dataclass, field

from .exceptions import ValidationError


@dataclass
class Task:
    """Represents a single todo item.

    A Task is the core domain entity of the application. It contains
    a title describing what needs to be done and tracks completion status.

    Attributes:
        id: Unique numeric identifier, None until persisted to repository
        title: Text description of the task (required, non-empty)
        is_completed: Whether the task has been completed (default False)

    Example:
        >>> task = Task(id=None, title="Buy groceries")
        >>> task.validate()  # No error
        >>> task.mark_complete()
        >>> task.is_completed
        True
    """

    id: int | None
    title: str
    is_completed: bool = field(default=False)

    def validate(self) -> None:
        """Validate the task data.

        Checks that the title is not empty and not whitespace-only.

        Raises:
            ValidationError: If title is empty or whitespace-only

        References:
            - data-model.md § Validation Rules
            - spec.md § FR-007
        """
        if not self.title:
            raise ValidationError("Task title cannot be empty.")

        if not self.title.strip():
            raise ValidationError("Task title cannot be only whitespace.")

    def mark_complete(self) -> None:
        """Mark this task as completed.

        Sets is_completed to True.

        References:
            - data-model.md § State Transitions
        """
        self.is_completed = True

    def mark_incomplete(self) -> None:
        """Mark this task as incomplete.

        Sets is_completed to False.

        References:
            - data-model.md § State Transitions
        """
        self.is_completed = False
