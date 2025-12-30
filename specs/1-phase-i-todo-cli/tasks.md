# Tasks: Phase I - In-Memory Todo CLI

**Input**: Design documents from `/specs/1-phase-i-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/task_service.md

**Tests**: Tests are included as the specification and constitution require test coverage.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, etc.)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow clean architecture: `src/domain/`, `src/application/`, `src/infrastructure/`, `src/cli/`

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Create project structure and configuration files

**References**: plan.md § Project Structure

- [x] T001 Create project root directories: `src/`, `src/domain/`, `src/application/`, `src/infrastructure/`, `src/cli/`, `tests/`, `tests/unit/`, `tests/integration/`
- [x] T002 [P] Create `src/__init__.py` with empty content
- [x] T003 [P] Create `src/domain/__init__.py` with empty content
- [x] T004 [P] Create `src/application/__init__.py` with empty content
- [x] T005 [P] Create `src/infrastructure/__init__.py` with empty content
- [x] T006 [P] Create `src/cli/__init__.py` with empty content
- [x] T007 [P] Create `tests/__init__.py` with empty content
- [x] T008 [P] Create `tests/unit/__init__.py` with empty content
- [x] T009 [P] Create `tests/integration/__init__.py` with empty content
- [x] T010 Create `pyproject.toml` with project metadata and pytest configuration

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Core Domain & Infrastructure)

**Purpose**: Core domain model, exceptions, repository - BLOCKS all user stories

**References**: plan.md § Design Decisions D1, D2, D4; data-model.md § Entities, Exception Types

### Exception Classes

- [x] T011 Create base exception `TodoAppError` in `src/domain/exceptions.py`
- [x] T012 [P] Create `ValidationError` exception in `src/domain/exceptions.py`
- [x] T013 [P] Create `TaskNotFoundError` exception in `src/domain/exceptions.py`

### Task Entity

- [x] T014 Create `Task` dataclass in `src/domain/task.py` with fields: id (int|None), title (str), is_completed (bool=False)
- [x] T015 Implement `Task.validate()` method that raises `ValidationError` for empty/whitespace titles in `src/domain/task.py`
- [x] T016 [P] Implement `Task.mark_complete()` method in `src/domain/task.py`
- [x] T017 [P] Implement `Task.mark_incomplete()` method in `src/domain/task.py`

### Task Repository

- [x] T018 Create `TaskRepository` class in `src/infrastructure/task_repository.py` with `_tasks: dict[int, Task]` and `_next_id: int = 1`
- [x] T019 Implement `TaskRepository.add()` method that assigns ID and stores task in `src/infrastructure/task_repository.py`
- [x] T020 [P] Implement `TaskRepository.get()` method that returns task or None in `src/infrastructure/task_repository.py`
- [x] T021 [P] Implement `TaskRepository.get_all()` method that returns all tasks in creation order in `src/infrastructure/task_repository.py`
- [x] T022 [P] Implement `TaskRepository.update()` method in `src/infrastructure/task_repository.py`
- [x] T023 [P] Implement `TaskRepository.delete()` method that returns bool in `src/infrastructure/task_repository.py`

### Task Service

- [x] T024 Create `TaskService` class in `src/application/task_service.py` with repository dependency injection
- [x] T025 Implement `TaskService.add_task()` method per contract in `src/application/task_service.py`
- [x] T026 [P] Implement `TaskService.get_all_tasks()` method per contract in `src/application/task_service.py`
- [x] T027 [P] Implement `TaskService.get_task()` method per contract in `src/application/task_service.py`
- [x] T028 Implement `TaskService.update_task()` method per contract in `src/application/task_service.py`
- [x] T029 [P] Implement `TaskService.delete_task()` method per contract in `src/application/task_service.py`
- [x] T030 [P] Implement `TaskService.toggle_completion()` method per contract in `src/application/task_service.py`

### Unit Tests for Foundational

- [x] T031 Create `tests/unit/test_task.py` with tests for Task entity validation, mark_complete, mark_incomplete
- [x] T032 [P] Create `tests/unit/test_task_repository.py` with tests for all repository methods
- [x] T033 [P] Create `tests/unit/test_task_service.py` with tests for all service methods using mock repository

**Checkpoint**: Foundation ready - all domain, repository, and service logic testable independently

---

## Phase 3: User Stories 1, 2, 6 - Core CLI (Priority: P1) MVP

**Goal**: Implement the menu loop with Add Task, View Tasks, and Exit functionality

**Independent Test**: Launch app, add a task, view tasks to see it listed, exit cleanly

**References**: spec.md § US1, US2, US6; plan.md § D3, Menu Structure, Task Display Format, Error Messages

### CLI Formatters

- [x] T034 [US1] Create `format_task_added()` function in `src/cli/formatters.py` that returns success message with task ID
- [x] T035 [P] [US2] Create `format_task_list()` function in `src/cli/formatters.py` that formats tasks as table (ID, Status, Title)
- [x] T036 [P] [US2] Create `format_empty_list()` function in `src/cli/formatters.py` that returns "No tasks found" message
- [x] T037 [P] [US1] Create `format_error()` function in `src/cli/formatters.py` for generic error display

### CLI Menu

- [x] T038 [US1] Create `display_welcome()` function in `src/cli/menu.py` that prints welcome banner
- [x] T039 [US1] Create `display_menu()` function in `src/cli/menu.py` that prints numbered menu options 1-7
- [x] T040 [P] [US1] Create `get_user_choice()` function in `src/cli/menu.py` that reads and returns user input
- [x] T041 [P] [US1] Create `get_task_title()` function in `src/cli/menu.py` that prompts for and returns task title
- [x] T042 [P] [US1] Create `display_invalid_choice()` function in `src/cli/menu.py` for invalid menu selection

### CLI Handlers

- [x] T043 [US1] Create `handle_add_task()` function in `src/cli/handlers.py` that prompts for title, calls service, displays result
- [x] T044 [P] [US2] Create `handle_view_tasks()` function in `src/cli/handlers.py` that calls service and displays formatted list
- [x] T045 [P] [US6] Create `handle_exit()` function in `src/cli/handlers.py` that displays goodbye message and returns exit signal

### Main Application Loop

- [x] T046 [US1] Create main loop in `src/main.py` with welcome, menu display, input handling, command dispatch
- [x] T047 [US1] Wire handlers to menu options in `src/main.py` (options 1, 2, 7 for this phase)
- [x] T048 [US1] Add error handling for ValidationError in add task flow in `src/cli/handlers.py`

### Integration Test for Phase 3

- [x] T049 [US1] Create `tests/integration/test_cli_workflows.py` with test for add task and view tasks workflow

**Checkpoint**: MVP complete - users can add tasks, view them, and exit. Application is functional.

---

## Phase 4: User Story 3 - Mark Complete/Incomplete (Priority: P2)

**Goal**: Allow users to toggle task completion status

**Independent Test**: Add task, mark complete, view to confirm status changed, mark incomplete, view again

**References**: spec.md § US3; plan.md § Menu Options Mapping

### CLI Extensions for Completion

- [x] T050 [US3] Create `get_task_id()` function in `src/cli/menu.py` that prompts for and validates numeric task ID
- [x] T051 [P] [US3] Create `format_task_completed()` function in `src/cli/formatters.py` for completion confirmation
- [x] T052 [P] [US3] Create `format_task_incompleted()` function in `src/cli/formatters.py` for incompletion confirmation
- [x] T053 [P] [US3] Create `format_task_not_found()` function in `src/cli/formatters.py` for not found error

### Completion Handlers

- [x] T054 [US3] Create `handle_mark_complete()` function in `src/cli/handlers.py` that prompts for ID, calls toggle, displays result
- [x] T055 [P] [US3] Create `handle_mark_incomplete()` function in `src/cli/handlers.py` (similar to complete handler)
- [x] T056 [US3] Wire handlers to menu options 5 and 6 in `src/main.py`
- [x] T057 [US3] Add error handling for TaskNotFoundError in completion handlers in `src/cli/handlers.py`

### Integration Test for Phase 4

- [x] T058 [US3] Add integration test for mark complete/incomplete workflow in `tests/integration/test_cli_workflows.py`

**Checkpoint**: Users can now track task completion status

---

## Phase 5: User Story 4 - Update Task Title (Priority: P3)

**Goal**: Allow users to modify task titles

**Independent Test**: Add task, update its title, view to confirm change

**References**: spec.md § US4; plan.md § Error Messages

### Update Handlers

- [x] T059 [US4] Create `format_task_updated()` function in `src/cli/formatters.py` for update confirmation
- [x] T060 [US4] Create `handle_update_task()` function in `src/cli/handlers.py` that prompts for ID and new title, calls service
- [x] T061 [US4] Wire handler to menu option 3 in `src/main.py`
- [x] T062 [US4] Add error handling for TaskNotFoundError and ValidationError in update handler in `src/cli/handlers.py`

### Integration Test for Phase 5

- [x] T063 [US4] Add integration test for update task workflow in `tests/integration/test_cli_workflows.py`

**Checkpoint**: Users can correct or improve task titles

---

## Phase 6: User Story 5 - Delete Task (Priority: P3)

**Goal**: Allow users to remove tasks they no longer need

**Independent Test**: Add task, delete it, view to confirm removal

**References**: spec.md § US5; plan.md § Error Messages

### Delete Handlers

- [x] T064 [US5] Create `format_task_deleted()` function in `src/cli/formatters.py` for deletion confirmation
- [x] T065 [US5] Create `handle_delete_task()` function in `src/cli/handlers.py` that prompts for ID, calls service, displays result
- [x] T066 [US5] Wire handler to menu option 4 in `src/main.py`
- [x] T067 [US5] Add error handling for TaskNotFoundError in delete handler in `src/cli/handlers.py`

### Integration Test for Phase 6

- [x] T068 [US5] Add integration test for delete task workflow in `tests/integration/test_cli_workflows.py`

**Checkpoint**: All CRUD operations complete

---

## Phase 7: Polish & Edge Cases

**Purpose**: Handle edge cases, improve error handling, verify all acceptance criteria

**References**: spec.md § Edge Cases; plan.md § Error Messages

- [x] T069 Add empty list handling for update/delete/mark operations - display helpful message in `src/cli/handlers.py`
- [x] T070 [P] Add invalid ID format handling (non-numeric input) in `src/cli/menu.py` get_task_id function
- [x] T071 [P] Add title truncation with ellipsis for long titles (>50 chars) in `src/cli/formatters.py` format_task_list
- [x] T072 Run all tests and verify 80%+ coverage for domain and application layers
- [x] T073 Manual walkthrough of all acceptance scenarios from spec.md

**Checkpoint**: Phase I complete - all features implemented and tested

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **US1+US2+US6 (Phase 3)**: Depends on Foundational - delivers MVP
- **US3 (Phase 4)**: Depends on Phase 3 (needs menu loop and get_task_id)
- **US4 (Phase 5)**: Depends on Phase 3 (needs menu loop and get_task_id)
- **US5 (Phase 6)**: Depends on Phase 3 (needs menu loop and get_task_id)
- **Polish (Phase 7)**: Depends on all story phases complete

### User Story Dependencies

- **US1 (Add Task)**: Core MVP - no dependencies on other stories
- **US2 (View Tasks)**: Depends on US1 for meaningful testing (needs tasks to view)
- **US3 (Mark Complete)**: Depends on US1+US2 for meaningful testing
- **US4 (Update Task)**: Depends on US1+US2 for meaningful testing
- **US5 (Delete Task)**: Depends on US1+US2 for meaningful testing
- **US6 (Exit)**: No dependencies - but tested with MVP

### Within Each Phase

- Formatters before handlers (handlers use formatters)
- Menu functions before handlers (handlers use menu functions)
- Handlers before main.py wiring
- Implementation before integration tests

### Parallel Opportunities

- All Setup `__init__.py` files (T002-T009) can run in parallel
- Exception classes (T012, T013) can run in parallel after T011
- Task methods (T016, T017) can run in parallel after T015
- Repository methods (T020-T023) can run in parallel after T019
- Service methods (T026, T027, T029, T030) can run in parallel
- Formatter functions within each phase can run in parallel
- Unit tests (T031, T032, T033) can run in parallel after implementation

---

## Parallel Execution Examples

### Phase 1: Setup Parallelization

```bash
# All __init__.py files can be created in parallel:
Task: T002 "Create src/__init__.py"
Task: T003 "Create src/domain/__init__.py"
Task: T004 "Create src/application/__init__.py"
Task: T005 "Create src/infrastructure/__init__.py"
Task: T006 "Create src/cli/__init__.py"
Task: T007 "Create tests/__init__.py"
Task: T008 "Create tests/unit/__init__.py"
Task: T009 "Create tests/integration/__init__.py"
```

### Phase 2: Repository Methods Parallelization

```bash
# After T019 (add method), these can run in parallel:
Task: T020 "Implement TaskRepository.get()"
Task: T021 "Implement TaskRepository.get_all()"
Task: T022 "Implement TaskRepository.update()"
Task: T023 "Implement TaskRepository.delete()"
```

### Phase 3: Formatter Parallelization

```bash
# Formatters can be created in parallel:
Task: T034 "Create format_task_added()"
Task: T035 "Create format_task_list()"
Task: T036 "Create format_empty_list()"
Task: T037 "Create format_error()"
```

---

## Implementation Strategy

### MVP First (Phase 3 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: US1+US2+US6 (Add, View, Exit)
4. **STOP and VALIDATE**: Test core workflow independently
5. Demo if ready - users can add and view tasks

### Incremental Delivery

1. Setup + Foundational → Core infrastructure ready
2. Add Phase 3 (MVP) → Test independently → Demo (users can add, view, exit)
3. Add Phase 4 (Complete/Incomplete) → Test independently → Demo
4. Add Phase 5 (Update) → Test independently → Demo
5. Add Phase 6 (Delete) → Test independently → Demo
6. Add Phase 7 (Polish) → Final testing → Release

### Sequential Single Developer

1. T001 → T010 (Setup)
2. T011 → T033 (Foundational + tests)
3. T034 → T049 (MVP)
4. T050 → T058 (Completion)
5. T059 → T063 (Update)
6. T064 → T068 (Delete)
7. T069 → T073 (Polish)

---

## Task Summary

| Phase | Description | Task Count | Parallel Tasks |
|-------|-------------|------------|----------------|
| 1 | Setup | 10 | 8 |
| 2 | Foundational | 23 | 14 |
| 3 | US1+US2+US6 (MVP) | 16 | 9 |
| 4 | US3 (Complete) | 9 | 4 |
| 5 | US4 (Update) | 5 | 0 |
| 6 | US5 (Delete) | 5 | 0 |
| 7 | Polish | 5 | 2 |
| **Total** | | **73** | **37** |

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability
- Each user story phase is independently testable after Phase 3 MVP
- Verify tests fail before implementing (TDD approach)
- Commit after each task or logical group
- Stop at any checkpoint to validate independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
