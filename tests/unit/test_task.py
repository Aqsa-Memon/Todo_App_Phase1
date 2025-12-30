"""Unit tests for Task entity.

Tests cover:
- Task creation
- Validation (empty title, whitespace-only title)
- State transitions (mark_complete, mark_incomplete)

References:
- data-model.md § Task Entity
- spec.md § FR-007
"""

import pytest

from src.domain.task import Task
from src.domain.exceptions import ValidationError


class TestTaskCreation:
    """Tests for Task entity creation."""

    def test_create_task_with_valid_title(self) -> None:
        """Task can be created with a valid title."""
        task = Task(id=None, title="Buy groceries")

        assert task.id is None
        assert task.title == "Buy groceries"
        assert task.is_completed is False

    def test_create_task_with_id(self) -> None:
        """Task can be created with an assigned ID."""
        task = Task(id=1, title="Call mom")

        assert task.id == 1
        assert task.title == "Call mom"

    def test_create_task_defaults_to_incomplete(self) -> None:
        """New tasks default to incomplete status."""
        task = Task(id=None, title="Test task")

        assert task.is_completed is False

    def test_create_task_with_completed_status(self) -> None:
        """Task can be created with completed status."""
        task = Task(id=1, title="Done task", is_completed=True)

        assert task.is_completed is True


class TestTaskValidation:
    """Tests for Task validation logic."""

    def test_validate_valid_title_passes(self) -> None:
        """Validation passes for valid title."""
        task = Task(id=None, title="Valid task title")

        # Should not raise
        task.validate()

    def test_validate_empty_title_raises_error(self) -> None:
        """Validation fails for empty title."""
        task = Task(id=None, title="")

        with pytest.raises(ValidationError) as exc_info:
            task.validate()

        assert "cannot be empty" in str(exc_info.value)

    def test_validate_whitespace_title_raises_error(self) -> None:
        """Validation fails for whitespace-only title."""
        task = Task(id=None, title="   ")

        with pytest.raises(ValidationError) as exc_info:
            task.validate()

        assert "whitespace" in str(exc_info.value).lower()

    def test_validate_title_with_spaces_passes(self) -> None:
        """Validation passes for title with spaces (not whitespace-only)."""
        task = Task(id=None, title="  Buy groceries  ")

        # Should not raise
        task.validate()


class TestTaskStateTransitions:
    """Tests for Task state transition methods."""

    def test_mark_complete_sets_is_completed_true(self) -> None:
        """mark_complete() sets is_completed to True."""
        task = Task(id=1, title="Test task", is_completed=False)

        task.mark_complete()

        assert task.is_completed is True

    def test_mark_incomplete_sets_is_completed_false(self) -> None:
        """mark_incomplete() sets is_completed to False."""
        task = Task(id=1, title="Test task", is_completed=True)

        task.mark_incomplete()

        assert task.is_completed is False

    def test_mark_complete_on_completed_task(self) -> None:
        """mark_complete() on already completed task stays completed."""
        task = Task(id=1, title="Test task", is_completed=True)

        task.mark_complete()

        assert task.is_completed is True

    def test_mark_incomplete_on_incomplete_task(self) -> None:
        """mark_incomplete() on already incomplete task stays incomplete."""
        task = Task(id=1, title="Test task", is_completed=False)

        task.mark_incomplete()

        assert task.is_completed is False
