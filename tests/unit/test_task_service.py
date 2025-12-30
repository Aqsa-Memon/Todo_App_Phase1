"""Unit tests for TaskService.

Tests cover:
- Adding tasks
- Getting all tasks
- Getting single task
- Updating tasks
- Deleting tasks
- Toggling completion status
- Error handling

References:
- contracts/task_service.md § Interface Definition
- spec.md § Functional Requirements
"""

import pytest

from src.domain.task import Task
from src.domain.exceptions import ValidationError, TaskNotFoundError
from src.application.task_service import TaskService
from src.infrastructure.task_repository import TaskRepository


@pytest.fixture
def service() -> TaskService:
    """Create a TaskService with a fresh repository."""
    return TaskService(TaskRepository())


class TestTaskServiceAddTask:
    """Tests for TaskService.add_task() method."""

    def test_add_task_creates_task(self, service: TaskService) -> None:
        """add_task() creates and returns a new task."""
        task = service.add_task("Buy groceries")

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.is_completed is False

    def test_add_task_strips_whitespace(self, service: TaskService) -> None:
        """add_task() strips leading/trailing whitespace from title."""
        task = service.add_task("  Buy groceries  ")

        assert task.title == "Buy groceries"

    def test_add_task_empty_title_raises_error(self, service: TaskService) -> None:
        """add_task() raises ValidationError for empty title."""
        with pytest.raises(ValidationError) as exc_info:
            service.add_task("")

        assert "empty" in str(exc_info.value).lower()

    def test_add_task_whitespace_title_raises_error(self, service: TaskService) -> None:
        """add_task() raises ValidationError for whitespace-only title."""
        with pytest.raises(ValidationError) as exc_info:
            service.add_task("   ")

        # After strip, whitespace becomes empty, so error says "empty"
        assert "empty" in str(exc_info.value).lower()


class TestTaskServiceGetAllTasks:
    """Tests for TaskService.get_all_tasks() method."""

    def test_get_all_tasks_empty(self, service: TaskService) -> None:
        """get_all_tasks() returns empty list when no tasks exist."""
        result = service.get_all_tasks()

        assert result == []

    def test_get_all_tasks_returns_all(self, service: TaskService) -> None:
        """get_all_tasks() returns all tasks."""
        service.add_task("Task 1")
        service.add_task("Task 2")

        result = service.get_all_tasks()

        assert len(result) == 2

    def test_get_all_tasks_preserves_order(self, service: TaskService) -> None:
        """get_all_tasks() returns tasks in creation order."""
        service.add_task("First")
        service.add_task("Second")

        result = service.get_all_tasks()

        assert result[0].title == "First"
        assert result[1].title == "Second"


class TestTaskServiceGetTask:
    """Tests for TaskService.get_task() method."""

    def test_get_task_returns_task(self, service: TaskService) -> None:
        """get_task() returns the requested task."""
        added = service.add_task("Test task")

        result = service.get_task(added.id)

        assert result.id == added.id
        assert result.title == "Test task"

    def test_get_task_not_found_raises_error(self, service: TaskService) -> None:
        """get_task() raises TaskNotFoundError for invalid ID."""
        with pytest.raises(TaskNotFoundError) as exc_info:
            service.get_task(999)

        assert exc_info.value.task_id == 999


class TestTaskServiceUpdateTask:
    """Tests for TaskService.update_task() method."""

    def test_update_task_changes_title(self, service: TaskService) -> None:
        """update_task() changes the task title."""
        task = service.add_task("Original")

        updated = service.update_task(task.id, "Updated")

        assert updated.title == "Updated"

    def test_update_task_strips_whitespace(self, service: TaskService) -> None:
        """update_task() strips whitespace from new title."""
        task = service.add_task("Original")

        updated = service.update_task(task.id, "  Updated  ")

        assert updated.title == "Updated"

    def test_update_task_not_found_raises_error(self, service: TaskService) -> None:
        """update_task() raises TaskNotFoundError for invalid ID."""
        with pytest.raises(TaskNotFoundError) as exc_info:
            service.update_task(999, "New title")

        assert exc_info.value.task_id == 999

    def test_update_task_empty_title_raises_error(self, service: TaskService) -> None:
        """update_task() raises ValidationError for empty title."""
        task = service.add_task("Original")

        with pytest.raises(ValidationError):
            service.update_task(task.id, "")

    def test_update_task_preserves_completion_status(self, service: TaskService) -> None:
        """update_task() does not change completion status."""
        task = service.add_task("Original")
        service.toggle_completion(task.id)  # Mark complete

        updated = service.update_task(task.id, "Updated")

        assert updated.is_completed is True


class TestTaskServiceDeleteTask:
    """Tests for TaskService.delete_task() method."""

    def test_delete_task_removes_task(self, service: TaskService) -> None:
        """delete_task() removes the task."""
        task = service.add_task("To delete")

        service.delete_task(task.id)

        with pytest.raises(TaskNotFoundError):
            service.get_task(task.id)

    def test_delete_task_not_found_raises_error(self, service: TaskService) -> None:
        """delete_task() raises TaskNotFoundError for invalid ID."""
        with pytest.raises(TaskNotFoundError) as exc_info:
            service.delete_task(999)

        assert exc_info.value.task_id == 999


class TestTaskServiceToggleCompletion:
    """Tests for TaskService.toggle_completion() method."""

    def test_toggle_incomplete_to_complete(self, service: TaskService) -> None:
        """toggle_completion() marks incomplete task as complete."""
        task = service.add_task("Test task")
        assert task.is_completed is False

        toggled = service.toggle_completion(task.id)

        assert toggled.is_completed is True

    def test_toggle_complete_to_incomplete(self, service: TaskService) -> None:
        """toggle_completion() marks complete task as incomplete."""
        task = service.add_task("Test task")
        service.toggle_completion(task.id)  # Now complete

        toggled = service.toggle_completion(task.id)

        assert toggled.is_completed is False

    def test_toggle_not_found_raises_error(self, service: TaskService) -> None:
        """toggle_completion() raises TaskNotFoundError for invalid ID."""
        with pytest.raises(TaskNotFoundError) as exc_info:
            service.toggle_completion(999)

        assert exc_info.value.task_id == 999

    def test_toggle_preserves_title(self, service: TaskService) -> None:
        """toggle_completion() does not change task title."""
        task = service.add_task("Test task")

        toggled = service.toggle_completion(task.id)

        assert toggled.title == "Test task"
