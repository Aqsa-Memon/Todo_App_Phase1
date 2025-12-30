# Data Model: Phase I - In-Memory Todo CLI

**Date**: 2025-12-26
**Branch**: `1-phase-i-todo-cli`

## Entities

### Task

The core entity representing a single todo item.

| Field | Type | Constraints | Default | Description |
|-------|------|-------------|---------|-------------|
| `id` | `int \| None` | Positive integer, unique | `None` | Auto-assigned by repository |
| `title` | `str` | Non-empty, non-whitespace, max 200 chars (display) | Required | Task description |
| `is_completed` | `bool` | - | `False` | Completion status |

**Validation Rules**:
- `title` MUST NOT be empty string (`""`)
- `title` MUST NOT be whitespace-only (e.g., `"   "`)
- `title` has no hard character limit but displays truncated at 200 chars
- `id` is `None` until the task is added to the repository
- `id` once assigned is immutable

**State Transitions**:

```
                 mark_complete()
    ┌──────────────────────────────────────┐
    │                                      ▼
┌───────────┐                        ┌───────────┐
│ Incomplete │                        │ Complete  │
│ (default)  │                        │           │
└───────────┘                        └───────────┘
    ▲                                      │
    │                                      │
    └──────────────────────────────────────┘
                mark_incomplete()
```

**Invariants**:
- A task with `id=None` has not been persisted
- A persisted task always has a positive integer `id`
- `is_completed` can only be `True` or `False`

## Repository Schema

### In-Memory Storage Structure

```python
class TaskRepository:
    _tasks: dict[int, Task]  # Primary storage: {id: Task}
    _next_id: int            # Counter for ID generation, starts at 1
```

**Storage Guarantees**:
- Tasks are stored by ID for O(1) lookup
- Iteration order matches insertion order (Python 3.7+ dict ordering)
- IDs are never reused within a session
- No persistence beyond application lifetime

## Data Flow

### Create Task Flow

```
User Input              CLI Layer               Service Layer           Repository
    │                       │                        │                      │
    │  "Buy groceries"      │                        │                      │
    │──────────────────────>│                        │                      │
    │                       │  add_task(title)       │                      │
    │                       │───────────────────────>│                      │
    │                       │                        │  Task(title)         │
    │                       │                        │  task.validate()     │
    │                       │                        │  repo.add(task)      │
    │                       │                        │─────────────────────>│
    │                       │                        │                      │ task.id = 1
    │                       │                        │                      │ store task
    │                       │                        │<─────────────────────│
    │                       │  Task(id=1, ...)       │                      │
    │                       │<───────────────────────│                      │
    │  "Task added: #1"     │                        │                      │
    │<──────────────────────│                        │                      │
```

### Update Task Flow

```
User Input              CLI Layer               Service Layer           Repository
    │                       │                        │                      │
    │  ID=1, "New title"    │                        │                      │
    │──────────────────────>│                        │                      │
    │                       │  update_task(1, title) │                      │
    │                       │───────────────────────>│                      │
    │                       │                        │  repo.get(1)         │
    │                       │                        │─────────────────────>│
    │                       │                        │<─────────────────────│
    │                       │                        │  task or None        │
    │                       │                        │                      │
    │                       │                        │  if None: raise      │
    │                       │                        │  TaskNotFoundError   │
    │                       │                        │                      │
    │                       │                        │  task.title = title  │
    │                       │                        │  task.validate()     │
    │                       │                        │  repo.update(task)   │
    │                       │                        │─────────────────────>│
    │                       │                        │<─────────────────────│
    │                       │  Task(id=1, ...)       │                      │
    │                       │<───────────────────────│                      │
    │  "Task updated: #1"   │                        │                      │
    │<──────────────────────│                        │                      │
```

## Exception Types

### TodoAppError (Base)

Base exception for all application errors.

```python
class TodoAppError(Exception):
    """Base exception for Todo application."""
    pass
```

### TaskNotFoundError

Raised when a task with the specified ID does not exist.

```python
class TaskNotFoundError(TodoAppError):
    """Raised when task ID is not found."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"No task found with ID {task_id}")
```

### ValidationError

Raised when task data fails validation.

```python
class ValidationError(TodoAppError):
    """Raised when task validation fails."""
    def __init__(self, message: str):
        super().__init__(message)
```

## Sample Data

### Initial State

```python
repository._tasks = {}
repository._next_id = 1
```

### After Adding 3 Tasks

```python
repository._tasks = {
    1: Task(id=1, title="Buy groceries", is_completed=False),
    2: Task(id=2, title="Call mom", is_completed=True),
    3: Task(id=3, title="Finish report", is_completed=False),
}
repository._next_id = 4
```

### After Deleting Task #2

```python
repository._tasks = {
    1: Task(id=1, title="Buy groceries", is_completed=False),
    3: Task(id=3, title="Finish report", is_completed=False),
}
repository._next_id = 4  # Still 4, IDs not reused
```
