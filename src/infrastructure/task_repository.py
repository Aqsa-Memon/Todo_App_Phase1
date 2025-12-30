"""In-memory task repository for the Todo application.

This module provides the data storage layer using Python's dict
for O(1) task lookups by ID.

References:
- data-model.md § Repository Schema
- plan.md § D1: Task Identification Strategy
- plan.md § D2: In-Memory Data Structure
"""

from src.domain.task import Task


class TaskRepository:
    """In-memory storage for Task entities.

    Provides CRUD operations for tasks with automatic ID assignment.
    Tasks are stored in a dictionary keyed by ID for O(1) lookups.
    IDs are sequential integers starting from 1 and are never reused.

    Attributes:
        _tasks: Dictionary mapping task IDs to Task objects
        _next_id: Counter for the next available task ID

    Example:
        >>> repo = TaskRepository()
        >>> task = Task(id=None, title="Test task")
        >>> saved = repo.add(task)
        >>> saved.id
        1
    """

    def __init__(self) -> None:
        """Initialize an empty task repository."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, task: Task) -> Task:
        """Add a new task to the repository.

        Assigns a unique sequential ID to the task and stores it.

        Args:
            task: The task to add (id field will be overwritten)

        Returns:
            The task with its assigned ID

        References:
            - plan.md § D1: Task Identification Strategy
        """
        task.id = self._next_id
        self._next_id += 1
        self._tasks[task.id] = task
        return task

    def get(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all(self) -> list[Task]:
        """Retrieve all tasks in creation order.

        Returns:
            List of all tasks, preserving insertion order.
            Empty list if no tasks exist.

        References:
            - data-model.md § Storage Guarantees (Python 3.7+ dict ordering)
        """
        return list(self._tasks.values())

    def update(self, task: Task) -> Task:
        """Update an existing task in the repository.

        The task must already exist (have a valid ID in the repository).
        This method assumes the caller has already verified the task exists.

        Args:
            task: The task with updated data

        Returns:
            The updated task
        """
        if task.id is not None:
            self._tasks[task.id] = task
        return task

    def delete(self, task_id: int) -> bool:
        """Remove a task from the repository.

        Args:
            task_id: The unique identifier of the task to delete

        Returns:
            True if the task was deleted, False if not found

        Note:
            Deleted task IDs are never reused within a session.
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
