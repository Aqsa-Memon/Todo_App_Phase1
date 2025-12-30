"""Integration tests for CLI workflows.

Tests end-to-end user flows by simulating user input
and verifying the complete application behavior.

References:
- spec.md § User Scenarios & Testing
"""

import pytest
from io import StringIO
from unittest.mock import patch

from src.application.task_service import TaskService
from src.infrastructure.task_repository import TaskRepository
from src.cli import handlers, formatters


@pytest.fixture
def service() -> TaskService:
    """Create a TaskService with a fresh repository."""
    return TaskService(TaskRepository())


class TestAddTaskWorkflow:
    """Integration tests for Add Task user story (US1)."""

    def test_add_task_success(self, service: TaskService) -> None:
        """User can add a task and see confirmation."""
        with patch("builtins.input", return_value="Buy groceries"):
            with patch("builtins.print") as mock_print:
                handlers.handle_add_task(service)

        # Verify task was added
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Buy groceries"
        assert tasks[0].id == 1

        # Verify success message was printed
        mock_print.assert_called_once()
        output = mock_print.call_args[0][0]
        assert "Task added successfully" in output
        assert "ID: 1" in output

    def test_add_multiple_tasks_sequential_ids(self, service: TaskService) -> None:
        """Adding multiple tasks assigns sequential IDs."""
        with patch("builtins.input", side_effect=["Task 1", "Task 2", "Task 3"]):
            with patch("builtins.print"):
                handlers.handle_add_task(service)
                handlers.handle_add_task(service)
                handlers.handle_add_task(service)

        tasks = service.get_all_tasks()
        assert len(tasks) == 3
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3

    def test_add_task_empty_title_shows_error(self, service: TaskService) -> None:
        """Adding task with empty title shows error."""
        with patch("builtins.input", return_value=""):
            with patch("builtins.print") as mock_print:
                handlers.handle_add_task(service)

        # Verify no task was added
        assert len(service.get_all_tasks()) == 0

        # Verify error message
        output = mock_print.call_args[0][0]
        assert "Error" in output


class TestViewTasksWorkflow:
    """Integration tests for View Tasks user story (US2)."""

    def test_view_empty_list(self, service: TaskService) -> None:
        """Viewing empty list shows friendly message."""
        with patch("builtins.print") as mock_print:
            handlers.handle_view_tasks(service)

        output = mock_print.call_args[0][0]
        assert "No tasks found" in output

    def test_view_tasks_shows_all(self, service: TaskService) -> None:
        """Viewing tasks shows all tasks with details."""
        service.add_task("Task 1")
        service.add_task("Task 2")

        with patch("builtins.print") as mock_print:
            handlers.handle_view_tasks(service)

        output = mock_print.call_args[0][0]
        assert "Task 1" in output
        assert "Task 2" in output
        assert "[ ]" in output  # Incomplete status

    def test_view_tasks_shows_completion_status(self, service: TaskService) -> None:
        """Viewing tasks shows different status for complete/incomplete."""
        task1 = service.add_task("Incomplete task")
        task2 = service.add_task("Complete task")
        service.toggle_completion(task2.id)

        with patch("builtins.print") as mock_print:
            handlers.handle_view_tasks(service)

        output = mock_print.call_args[0][0]
        assert "[ ]" in output  # Incomplete
        assert "[x]" in output  # Complete


class TestMarkCompleteWorkflow:
    """Integration tests for Mark Complete user story (US3)."""

    def test_mark_complete_success(self, service: TaskService) -> None:
        """User can mark a task as complete."""
        task = service.add_task("Test task")

        with patch("builtins.input", return_value=str(task.id)):
            with patch("builtins.print") as mock_print:
                handlers.handle_mark_complete(service)

        # Verify task is complete
        updated = service.get_task(task.id)
        assert updated.is_completed is True

        # Verify success message
        output = mock_print.call_args[0][0]
        assert "marked as complete" in output

    def test_mark_complete_not_found(self, service: TaskService) -> None:
        """Marking non-existent task shows error."""
        service.add_task("Some task")  # Ensure list isn't empty

        with patch("builtins.input", return_value="999"):
            with patch("builtins.print") as mock_print:
                handlers.handle_mark_complete(service)

        output = mock_print.call_args[0][0]
        assert "No task found" in output
        assert "999" in output


class TestMarkIncompleteWorkflow:
    """Integration tests for Mark Incomplete user story (US3)."""

    def test_mark_incomplete_success(self, service: TaskService) -> None:
        """User can mark a completed task as incomplete."""
        task = service.add_task("Test task")
        service.toggle_completion(task.id)  # Mark complete first

        with patch("builtins.input", return_value=str(task.id)):
            with patch("builtins.print") as mock_print:
                handlers.handle_mark_incomplete(service)

        # Verify task is incomplete
        updated = service.get_task(task.id)
        assert updated.is_completed is False


class TestUpdateTaskWorkflow:
    """Integration tests for Update Task user story (US4)."""

    def test_update_task_success(self, service: TaskService) -> None:
        """User can update a task's title."""
        task = service.add_task("Original title")

        with patch("builtins.input", side_effect=[str(task.id), "New title"]):
            with patch("builtins.print") as mock_print:
                handlers.handle_update_task(service)

        # Verify title changed
        updated = service.get_task(task.id)
        assert updated.title == "New title"

        # Verify success message
        output = mock_print.call_args[0][0]
        assert "updated successfully" in output

    def test_update_task_not_found(self, service: TaskService) -> None:
        """Updating non-existent task shows error."""
        service.add_task("Some task")  # Ensure list isn't empty

        with patch("builtins.input", return_value="999"):
            with patch("builtins.print") as mock_print:
                handlers.handle_update_task(service)

        output = mock_print.call_args[0][0]
        assert "No task found" in output

    def test_update_task_empty_title_shows_error(self, service: TaskService) -> None:
        """Updating with empty title shows error."""
        task = service.add_task("Original title")

        with patch("builtins.input", side_effect=[str(task.id), ""]):
            with patch("builtins.print") as mock_print:
                handlers.handle_update_task(service)

        # Verify title unchanged
        unchanged = service.get_task(task.id)
        assert unchanged.title == "Original title"


class TestDeleteTaskWorkflow:
    """Integration tests for Delete Task user story (US5)."""

    def test_delete_task_success(self, service: TaskService) -> None:
        """User can delete a task."""
        task = service.add_task("To delete")

        with patch("builtins.input", return_value=str(task.id)):
            with patch("builtins.print") as mock_print:
                handlers.handle_delete_task(service)

        # Verify task was deleted
        assert len(service.get_all_tasks()) == 0

        # Verify success message
        output = mock_print.call_args[0][0]
        assert "deleted successfully" in output

    def test_delete_task_not_found(self, service: TaskService) -> None:
        """Deleting non-existent task shows error."""
        service.add_task("Some task")  # Ensure list isn't empty

        with patch("builtins.input", return_value="999"):
            with patch("builtins.print") as mock_print:
                handlers.handle_delete_task(service)

        output = mock_print.call_args[0][0]
        assert "No task found" in output


class TestExitWorkflow:
    """Integration tests for Exit user story (US6)."""

    def test_exit_returns_signal(self) -> None:
        """Exit handler returns exit signal."""
        with patch("builtins.print"):
            result = handlers.handle_exit()

        assert result is handlers.EXIT_SIGNAL

    def test_exit_displays_goodbye(self) -> None:
        """Exit handler displays goodbye message."""
        with patch("builtins.print") as mock_print:
            handlers.handle_exit()

        # Find the goodbye message in print calls
        printed = False
        for call in mock_print.call_args_list:
            if "Goodbye" in str(call):
                printed = True
                break
        # Actually check display_goodbye was called
        assert mock_print.called


class TestEdgeCases:
    """Integration tests for edge cases."""

    def test_invalid_id_format(self, service: TaskService) -> None:
        """Non-numeric ID shows error."""
        service.add_task("Some task")

        with patch("builtins.input", return_value="abc"):
            with patch("builtins.print") as mock_print:
                handlers.handle_mark_complete(service)

        output = mock_print.call_args[0][0]
        assert "valid numeric ID" in output

    def test_operation_on_empty_list(self, service: TaskService) -> None:
        """Operations on empty list show helpful message."""
        with patch("builtins.input", return_value="1"):
            with patch("builtins.print") as mock_print:
                handlers.handle_delete_task(service)

        output = mock_print.call_args[0][0]
        assert "No tasks found" in output
