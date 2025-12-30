# Implementation Plan: Phase I - In-Memory Todo CLI

**Branch**: `1-phase-i-todo-cli` | **Date**: 2025-12-26 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/1-phase-i-todo-cli/spec.md`

## Summary

Implement an in-memory Python console application for basic todo task management. The
application provides a menu-driven text interface for CRUD operations on tasks stored
entirely in memory during runtime. No persistence, authentication, or external services.

This is a foundational Phase I implementation focusing on core domain logic and CLI
interaction patterns that will serve as the basis for future phases.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory (Python list/dict)
**Testing**: pytest
**Target Platform**: Any platform with Python 3.11+ (Windows, Linux, macOS)
**Project Type**: Single project (console application)
**Performance Goals**: Instant response for all operations (<100ms)
**Constraints**: No external dependencies, no persistence, single user
**Scale/Scope**: Single user, unlimited tasks during session (memory-limited)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-Driven Development | PASS | Following Constitution → Spec → Plan → Tasks → Implement |
| II. Agent Behavior Protocol | PASS | Implementing only approved spec features |
| III. Phase Governance | DEVIATION | See Complexity Tracking below |
| IV. Technology Stack | PARTIAL | Python 3.11+ (no FastAPI/SQLModel - intentional for CLI) |
| V. Clean Architecture | PASS | Separation of domain, application, and CLI layers |
| VI. Stateless Services | N/A | Not applicable - single-process CLI application |
| VII. Separation of Concerns | PASS | Clear boundaries between layers |
| VIII. Test-Driven Development | PASS | pytest for unit and integration tests |
| IX. Observability | MINIMAL | Console output only (appropriate for CLI) |
| X. Cloud-Native Readiness | N/A | Not applicable - local CLI application |

**Gate Result**: PASS with justified deviations

## Project Structure

### Documentation (this feature)

```text
specs/1-phase-i-todo-cli/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 research findings
├── data-model.md        # Task entity definition
├── quickstart.md        # How to run the application
├── contracts/           # Internal interface definitions
│   └── task_service.md  # Service interface contract
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Implementation tasks (created by /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── main.py              # Application entry point
├── domain/
│   ├── __init__.py
│   └── task.py          # Task entity
├── application/
│   ├── __init__.py
│   └── task_service.py  # Task management use cases
├── infrastructure/
│   ├── __init__.py
│   └── task_repository.py  # In-memory task storage
└── cli/
    ├── __init__.py
    ├── menu.py          # Menu display and navigation
    ├── handlers.py      # Command handlers
    └── formatters.py    # Output formatting

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task.py
│   └── test_task_service.py
└── integration/
    ├── __init__.py
    └── test_cli_workflows.py
```

**Structure Decision**: Single project structure following clean architecture. The `domain/`
layer contains the Task entity with no dependencies. The `application/` layer contains
business logic. The `infrastructure/` layer provides in-memory storage. The `cli/` layer
handles all user interaction.

## Complexity Tracking

| Deviation | Why Needed | Alternative Rejected Because |
|-----------|------------|------------------------------|
| No FastAPI/SQLModel | Phase I spec explicitly requires in-memory CLI only | Full API stack would violate spec scope boundaries |
| In-memory storage | Spec requirement FR-009: "no data persists after exit" | Persistence explicitly out of scope |
| No Neon DB | Database explicitly excluded in spec constraints | Would add unnecessary complexity for CLI app |

**Justification**: The constitution's Phase I definition (FastAPI/SQLModel/Neon) represents
the full production architecture. This simplified Phase I establishes core domain patterns
and business logic that will be reused when the full stack is introduced. The deviation
is approved via the specification which takes precedence for phase scope.

## Design Decisions

### D1: Task Identification Strategy

**Decision**: Sequential integer IDs starting from 1, never reused within a session.

**Rationale**: Simple, human-readable, and matches spec assumption. A counter in the
repository tracks the next available ID.

**Implementation**:
```python
class TaskRepository:
    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, task: Task) -> Task:
        task.id = self._next_id
        self._next_id += 1
        self._tasks[task.id] = task
        return task
```

### D2: In-Memory Data Structure

**Decision**: Dictionary with task ID as key for O(1) lookups.

**Rationale**: All operations (get, update, delete) require lookup by ID. Dictionary
provides constant-time access. List iteration for display preserves insertion order
in Python 3.7+.

**Implementation**:
```python
_tasks: dict[int, Task] = {}  # {id: Task}
```

### D3: CLI Control Flow

**Decision**: Infinite loop with menu display, input capture, command dispatch, and
return to menu.

**Rationale**: Matches FR-011 (return to main menu after operation) and standard CLI
patterns.

**Flow**:
```
1. Display welcome message (once)
2. LOOP:
   a. Display menu options
   b. Get user input
   c. Validate input
   d. Execute command handler
   e. Display result/error
   f. Continue to step 2a (unless exit)
3. Display goodbye message
4. Exit
```

### D4: Error Handling Strategy

**Decision**: Exceptions for domain errors, graceful handling in CLI layer.

**Error Types**:
- `TaskNotFoundError`: Invalid task ID
- `ValidationError`: Empty/whitespace title, invalid input format
- `EmptyTaskListError`: Operations on empty list (informational, not exception)

**Handling**:
- Domain/service exceptions bubble up to CLI handlers
- Handlers catch exceptions and display user-friendly messages
- Invalid menu input re-prompts without error state

### D5: Layer Responsibilities

| Layer | Responsibility | Dependencies |
|-------|----------------|--------------|
| `domain/` | Task entity, validation rules | None |
| `application/` | Use cases (add, update, delete, toggle, list) | domain |
| `infrastructure/` | In-memory storage, ID generation | domain |
| `cli/` | User input, menu display, output formatting | application |

**Dependency Rule**: Each layer only depends on inner layers (cli → application →
infrastructure → domain). Domain has no dependencies.

## Component Interfaces

### Task Entity (domain/task.py)

```python
@dataclass
class Task:
    id: int | None  # None until persisted
    title: str
    is_completed: bool = False

    def validate(self) -> None:
        """Raises ValidationError if title is empty/whitespace."""

    def mark_complete(self) -> None:
        """Sets is_completed to True."""

    def mark_incomplete(self) -> None:
        """Sets is_completed to False."""
```

### Task Service (application/task_service.py)

```python
class TaskService:
    def __init__(self, repository: TaskRepository):
        self._repository = repository

    def add_task(self, title: str) -> Task:
        """Creates and stores a new task. Raises ValidationError."""

    def get_all_tasks(self) -> list[Task]:
        """Returns all tasks in creation order."""

    def get_task(self, task_id: int) -> Task:
        """Returns task by ID. Raises TaskNotFoundError."""

    def update_task(self, task_id: int, title: str) -> Task:
        """Updates task title. Raises TaskNotFoundError, ValidationError."""

    def delete_task(self, task_id: int) -> None:
        """Removes task. Raises TaskNotFoundError."""

    def toggle_completion(self, task_id: int) -> Task:
        """Toggles task completion status. Raises TaskNotFoundError."""
```

### Task Repository (infrastructure/task_repository.py)

```python
class TaskRepository:
    def add(self, task: Task) -> Task:
        """Assigns ID and stores task. Returns task with ID."""

    def get(self, task_id: int) -> Task | None:
        """Returns task or None if not found."""

    def get_all(self) -> list[Task]:
        """Returns all tasks in creation order."""

    def update(self, task: Task) -> Task:
        """Updates existing task. Returns updated task."""

    def delete(self, task_id: int) -> bool:
        """Removes task. Returns True if deleted, False if not found."""
```

## Menu Structure

```text
========================================
       TODO APPLICATION - Phase I
========================================

Please select an option:

  1. Add Task
  2. View All Tasks
  3. Update Task
  4. Delete Task
  5. Mark Task Complete
  6. Mark Task Incomplete
  7. Exit

Enter your choice (1-7): _
```

**Menu Options Mapping**:
| Option | Handler | Service Method |
|--------|---------|----------------|
| 1 | `handle_add_task()` | `task_service.add_task()` |
| 2 | `handle_view_tasks()` | `task_service.get_all_tasks()` |
| 3 | `handle_update_task()` | `task_service.update_task()` |
| 4 | `handle_delete_task()` | `task_service.delete_task()` |
| 5 | `handle_mark_complete()` | `task_service.toggle_completion()` |
| 6 | `handle_mark_incomplete()` | `task_service.toggle_completion()` |
| 7 | `handle_exit()` | N/A |

## Task Display Format

```text
ID    Status      Title
----  ----------  --------------------------------------------------
1     [ ]         Buy groceries
2     [x]         Call mom
3     [ ]         Finish report for Monday meeting that is very lo...
```

**Format Rules**:
- ID: Left-aligned, 4 characters
- Status: `[ ]` for incomplete, `[x]` for complete
- Title: Truncated to 50 characters with `...` if longer

## Error Messages

| Error Condition | Message |
|-----------------|---------|
| Empty title | "Error: Task title cannot be empty." |
| Whitespace title | "Error: Task title cannot be only whitespace." |
| Task not found | "Error: No task found with ID {id}." |
| Invalid ID format | "Error: Please enter a valid numeric ID." |
| Invalid menu choice | "Invalid choice. Please enter a number between 1 and 7." |
| Empty task list | "No tasks found. Add a task to get started!" |

## Testing Strategy

### Unit Tests (tests/unit/)

- `test_task.py`: Task entity validation, state changes
- `test_task_service.py`: Service methods with mock repository

### Integration Tests (tests/integration/)

- `test_cli_workflows.py`: End-to-end user flows with simulated input

**Coverage Target**: 80%+ for domain and application layers.
