"""Task service for the Todo application.

This module provides the application layer service that orchestrates
task operations between the CLI and repository layers.

References:
- contracts/task_service.md § Interface Definition
- plan.md § Component Interfaces - Task Service
"""

from src.domain.task import Task
from src.domain.exceptions import TaskNotFoundError, ValidationError
from src.infrastructure.task_repository import TaskRepository


class TaskService:
    """Application service for task management operations.

    Provides use cases for creating, reading, updating, and deleting tasks.
    Enforces business rules and validation before delegating to the repository.

    Attributes:
        _repository: The task repository for data persistence

    Example:
        >>> repo = TaskRepository()
        >>> service = TaskService(repo)
        >>> task = service.add_task("Buy groceries")
        >>> task.id
        1
    """

    def __init__(self, repository: TaskRepository) -> None:
        """Initialize the service with a repository.

        Args:
            repository: The task repository for data storage
        """
        self._repository = repository

    def add_task(self, title: str) -> Task:
        """Create and store a new task.

        Args:
            title: The task title (will be stripped of leading/trailing whitespace)

        Returns:
            The created task with assigned ID

        Raises:
            ValidationError: If title is empty or whitespace-only

        References:
            - contracts/task_service.md § add_task
            - spec.md § FR-002, FR-007
        """
        # Strip whitespace from title
        cleaned_title = title.strip() if title else ""

        # Create task and validate
        task = Task(id=None, title=cleaned_title)
        task.validate()

        # Store and return
        return self._repository.add(task)

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks in creation order.

        Returns:
            List of all tasks, empty list if none exist

        References:
            - contracts/task_service.md § get_all_tasks
            - spec.md § FR-003
        """
        return self._repository.get_all()

    def get_task(self, task_id: int) -> Task:
        """Retrieve a single task by ID.

        Args:
            task_id: The task's unique identifier

        Returns:
            The requested task

        Raises:
            TaskNotFoundError: If no task exists with the given ID

        References:
            - contracts/task_service.md § get_task
        """
        task = self._repository.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return task

    def update_task(self, task_id: int, title: str) -> Task:
        """Update an existing task's title.

        Args:
            task_id: The task's unique identifier
            title: The new title (will be stripped of leading/trailing whitespace)

        Returns:
            The updated task

        Raises:
            TaskNotFoundError: If no task exists with the given ID
            ValidationError: If new title is empty or whitespace-only

        References:
            - contracts/task_service.md § update_task
            - spec.md § FR-004, FR-007
        """
        # Find existing task
        task = self._repository.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        # Clean and validate new title BEFORE modifying task
        cleaned_title = title.strip() if title else ""

        # Create a temporary task to validate the new title
        temp_task = Task(id=task.id, title=cleaned_title, is_completed=task.is_completed)
        temp_task.validate()

        # Only update if validation passed
        task.title = cleaned_title

        # Store and return
        return self._repository.update(task)

    def delete_task(self, task_id: int) -> None:
        """Remove a task from storage.

        Args:
            task_id: The task's unique identifier

        Raises:
            TaskNotFoundError: If no task exists with the given ID

        References:
            - contracts/task_service.md § delete_task
            - spec.md § FR-005
        """
        if not self._repository.delete(task_id):
            raise TaskNotFoundError(task_id)

    def toggle_completion(self, task_id: int) -> Task:
        """Toggle a task's completion status.

        If incomplete, marks as complete.
        If complete, marks as incomplete.

        Args:
            task_id: The task's unique identifier

        Returns:
            The updated task with new completion status

        Raises:
            TaskNotFoundError: If no task exists with the given ID

        References:
            - contracts/task_service.md § toggle_completion
            - spec.md § FR-006
        """
        task = self._repository.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        if task.is_completed:
            task.mark_incomplete()
        else:
            task.mark_complete()

        return self._repository.update(task)
