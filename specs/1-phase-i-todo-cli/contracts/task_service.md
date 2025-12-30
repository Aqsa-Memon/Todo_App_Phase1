# Contract: Task Service

**Date**: 2025-12-26
**Branch**: `1-phase-i-todo-cli`

## Overview

The `TaskService` class provides the application layer interface for all task operations.
It orchestrates between the CLI layer and the repository, enforcing business rules and
validation.

## Interface Definition

```python
from typing import Protocol
from domain.task import Task

class TaskServiceProtocol(Protocol):
    """Protocol defining the task service interface."""

    def add_task(self, title: str) -> Task:
        """
        Create and store a new task.

        Args:
            title: The task title (non-empty, non-whitespace)

        Returns:
            Task: The created task with assigned ID

        Raises:
            ValidationError: If title is empty or whitespace-only
        """
        ...

    def get_all_tasks(self) -> list[Task]:
        """
        Retrieve all tasks in creation order.

        Returns:
            list[Task]: All tasks, empty list if none exist
        """
        ...

    def get_task(self, task_id: int) -> Task:
        """
        Retrieve a single task by ID.

        Args:
            task_id: The task's unique identifier

        Returns:
            Task: The requested task

        Raises:
            TaskNotFoundError: If no task exists with the given ID
        """
        ...

    def update_task(self, task_id: int, title: str) -> Task:
        """
        Update an existing task's title.

        Args:
            task_id: The task's unique identifier
            title: The new title (non-empty, non-whitespace)

        Returns:
            Task: The updated task

        Raises:
            TaskNotFoundError: If no task exists with the given ID
            ValidationError: If new title is empty or whitespace-only
        """
        ...

    def delete_task(self, task_id: int) -> None:
        """
        Remove a task from storage.

        Args:
            task_id: The task's unique identifier

        Raises:
            TaskNotFoundError: If no task exists with the given ID
        """
        ...

    def toggle_completion(self, task_id: int) -> Task:
        """
        Toggle a task's completion status.

        If incomplete, marks as complete.
        If complete, marks as incomplete.

        Args:
            task_id: The task's unique identifier

        Returns:
            Task: The updated task with new completion status

        Raises:
            TaskNotFoundError: If no task exists with the given ID
        """
        ...
```

## Method Contracts

### add_task

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | `title` is a string |
| **Postconditions** | New task exists in repository with unique ID |
| **Invariants** | Existing tasks unchanged, ID counter incremented |
| **Side Effects** | Task stored in repository |

**Input Validation**:
- Title stripped of leading/trailing whitespace
- Empty string after strip → `ValidationError`
- Whitespace-only → `ValidationError`

### get_all_tasks

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | None |
| **Postconditions** | Returns list (possibly empty) |
| **Invariants** | Repository unchanged |
| **Side Effects** | None |

**Return Order**: Tasks returned in creation order (insertion order).

### get_task

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | `task_id` is a positive integer |
| **Postconditions** | Returns task or raises exception |
| **Invariants** | Repository unchanged |
| **Side Effects** | None |

### update_task

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | `task_id` is a positive integer, `title` is a string |
| **Postconditions** | Task title updated in repository |
| **Invariants** | Task ID unchanged, completion status unchanged |
| **Side Effects** | Task modified in repository |

**Validation Sequence**:
1. Find task by ID (or raise `TaskNotFoundError`)
2. Validate new title (or raise `ValidationError`)
3. Update task title
4. Return updated task

### delete_task

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | `task_id` is a positive integer |
| **Postconditions** | Task removed from repository |
| **Invariants** | Other tasks unchanged, ID not reused |
| **Side Effects** | Task removed from repository |

### toggle_completion

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | `task_id` is a positive integer |
| **Postconditions** | Task completion status inverted |
| **Invariants** | Task ID and title unchanged |
| **Side Effects** | Task modified in repository |

**State Transition**:
- `is_completed=False` → `is_completed=True`
- `is_completed=True` → `is_completed=False`

## Error Responses

| Method | Error | Condition |
|--------|-------|-----------|
| `add_task` | `ValidationError` | Empty/whitespace title |
| `get_task` | `TaskNotFoundError` | ID not in repository |
| `update_task` | `TaskNotFoundError` | ID not in repository |
| `update_task` | `ValidationError` | Empty/whitespace new title |
| `delete_task` | `TaskNotFoundError` | ID not in repository |
| `toggle_completion` | `TaskNotFoundError` | ID not in repository |

## Usage Examples

```python
# Create service with repository
repository = TaskRepository()
service = TaskService(repository)

# Add a task
task = service.add_task("Buy groceries")
# task.id = 1, task.title = "Buy groceries", task.is_completed = False

# List all tasks
tasks = service.get_all_tasks()
# [Task(id=1, title="Buy groceries", is_completed=False)]

# Mark complete
task = service.toggle_completion(1)
# task.is_completed = True

# Update title
task = service.update_task(1, "Buy groceries from Costco")
# task.title = "Buy groceries from Costco"

# Delete task
service.delete_task(1)
# Task removed, service.get_all_tasks() returns []

# Error handling
try:
    service.get_task(999)
except TaskNotFoundError as e:
    print(e)  # "No task found with ID 999"
```
