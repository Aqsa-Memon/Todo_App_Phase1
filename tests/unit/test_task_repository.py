"""Unit tests for TaskRepository.

Tests cover:
- Adding tasks with ID assignment
- Getting tasks by ID
- Getting all tasks
- Updating tasks
- Deleting tasks
- ID non-reuse after deletion

References:
- data-model.md § Repository Schema
- plan.md § D1, D2
"""

import pytest

from src.domain.task import Task
from src.infrastructure.task_repository import TaskRepository


class TestTaskRepositoryAdd:
    """Tests for TaskRepository.add() method."""

    def test_add_assigns_sequential_id(self) -> None:
        """add() assigns sequential IDs starting from 1."""
        repo = TaskRepository()
        task1 = Task(id=None, title="Task 1")
        task2 = Task(id=None, title="Task 2")

        saved1 = repo.add(task1)
        saved2 = repo.add(task2)

        assert saved1.id == 1
        assert saved2.id == 2

    def test_add_stores_task(self) -> None:
        """add() stores the task in the repository."""
        repo = TaskRepository()
        task = Task(id=None, title="Test task")

        saved = repo.add(task)
        retrieved = repo.get(saved.id)

        assert retrieved is not None
        assert retrieved.title == "Test task"

    def test_add_overwrites_existing_id(self) -> None:
        """add() assigns new ID even if task already has one."""
        repo = TaskRepository()
        task = Task(id=999, title="Pre-assigned ID")

        saved = repo.add(task)

        assert saved.id == 1  # Not 999


class TestTaskRepositoryGet:
    """Tests for TaskRepository.get() method."""

    def test_get_existing_task(self) -> None:
        """get() returns task when ID exists."""
        repo = TaskRepository()
        task = Task(id=None, title="Test task")
        saved = repo.add(task)

        retrieved = repo.get(saved.id)

        assert retrieved is not None
        assert retrieved.title == "Test task"

    def test_get_nonexistent_task_returns_none(self) -> None:
        """get() returns None when ID doesn't exist."""
        repo = TaskRepository()

        result = repo.get(999)

        assert result is None


class TestTaskRepositoryGetAll:
    """Tests for TaskRepository.get_all() method."""

    def test_get_all_empty_repository(self) -> None:
        """get_all() returns empty list when no tasks exist."""
        repo = TaskRepository()

        result = repo.get_all()

        assert result == []

    def test_get_all_returns_all_tasks(self) -> None:
        """get_all() returns all stored tasks."""
        repo = TaskRepository()
        repo.add(Task(id=None, title="Task 1"))
        repo.add(Task(id=None, title="Task 2"))
        repo.add(Task(id=None, title="Task 3"))

        result = repo.get_all()

        assert len(result) == 3

    def test_get_all_preserves_insertion_order(self) -> None:
        """get_all() returns tasks in creation order."""
        repo = TaskRepository()
        repo.add(Task(id=None, title="First"))
        repo.add(Task(id=None, title="Second"))
        repo.add(Task(id=None, title="Third"))

        result = repo.get_all()

        assert result[0].title == "First"
        assert result[1].title == "Second"
        assert result[2].title == "Third"


class TestTaskRepositoryUpdate:
    """Tests for TaskRepository.update() method."""

    def test_update_modifies_existing_task(self) -> None:
        """update() modifies an existing task."""
        repo = TaskRepository()
        task = repo.add(Task(id=None, title="Original"))
        task.title = "Updated"

        repo.update(task)
        retrieved = repo.get(task.id)

        assert retrieved is not None
        assert retrieved.title == "Updated"

    def test_update_completion_status(self) -> None:
        """update() can change completion status."""
        repo = TaskRepository()
        task = repo.add(Task(id=None, title="Task"))
        task.is_completed = True

        repo.update(task)
        retrieved = repo.get(task.id)

        assert retrieved is not None
        assert retrieved.is_completed is True


class TestTaskRepositoryDelete:
    """Tests for TaskRepository.delete() method."""

    def test_delete_existing_task_returns_true(self) -> None:
        """delete() returns True when task exists."""
        repo = TaskRepository()
        task = repo.add(Task(id=None, title="To delete"))

        result = repo.delete(task.id)

        assert result is True

    def test_delete_removes_task(self) -> None:
        """delete() removes task from repository."""
        repo = TaskRepository()
        task = repo.add(Task(id=None, title="To delete"))
        task_id = task.id

        repo.delete(task_id)

        assert repo.get(task_id) is None

    def test_delete_nonexistent_task_returns_false(self) -> None:
        """delete() returns False when task doesn't exist."""
        repo = TaskRepository()

        result = repo.delete(999)

        assert result is False

    def test_ids_not_reused_after_deletion(self) -> None:
        """IDs are not reused after task deletion."""
        repo = TaskRepository()
        task1 = repo.add(Task(id=None, title="Task 1"))
        repo.delete(task1.id)
        task2 = repo.add(Task(id=None, title="Task 2"))

        assert task2.id == 2  # Not 1 (reused)
