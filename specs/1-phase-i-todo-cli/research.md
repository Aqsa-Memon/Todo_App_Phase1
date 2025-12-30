# Research: Phase I - In-Memory Todo CLI

**Date**: 2025-12-26
**Branch**: `1-phase-i-todo-cli`

## Research Questions

### R1: Python In-Memory Data Structure for Task Storage

**Question**: What is the best data structure for storing tasks with O(1) lookup by ID?

**Decision**: `dict[int, Task]` (dictionary with integer keys)

**Rationale**:
- O(1) average case for get, set, delete operations
- Python 3.7+ guarantees insertion order preservation
- Native Python type, no external dependencies
- Memory efficient for the expected scale (hundreds of tasks)

**Alternatives Considered**:
- `list[Task]` with linear search: O(n) lookup, rejected for performance
- SQLite in-memory: Adds unnecessary complexity, rejected
- dataclass with `__hash__`: Would require additional lookup structure

### R2: ID Generation Strategy

**Question**: How should unique task IDs be generated?

**Decision**: Sequential integer counter starting at 1, never reused within session

**Rationale**:
- Human-readable and easy to type
- Predictable behavior for users
- Simple implementation (single counter variable)
- Matches spec assumption about sequential IDs

**Alternatives Considered**:
- UUID: Too long for CLI input, rejected
- Reusing deleted IDs: Could confuse users, explicitly rejected in spec
- Timestamp-based: Unnecessary complexity, rejected

### R3: Input Validation Approach

**Question**: Where should input validation occur?

**Decision**: Two-layer validation
1. Domain layer: Business rules (non-empty title, valid state transitions)
2. CLI layer: Input format (numeric ID parsing, menu choice validation)

**Rationale**:
- Separation of concerns: domain doesn't know about CLI
- Reusable: domain validation works regardless of interface
- Testable: each layer can be tested independently

**Alternatives Considered**:
- All validation in CLI: Would duplicate logic if API added later, rejected
- All validation in domain: Domain shouldn't know about input formats, rejected

### R4: Error Handling Pattern

**Question**: How should errors be communicated between layers?

**Decision**: Custom exception classes raised from domain/service, caught in CLI

**Exception Hierarchy**:
```
TodoAppError (base)
├── TaskNotFoundError
└── ValidationError
```

**Rationale**:
- Clear error types enable specific handling
- Exceptions naturally bubble up through call stack
- CLI can catch and format user-friendly messages
- No error codes or return tuples needed

**Alternatives Considered**:
- Return `Result[T, Error]`: More complex, not idiomatic Python
- String error messages: Loses type information, harder to handle
- Global error state: Anti-pattern, rejected

### R5: CLI Menu Loop Pattern

**Question**: What pattern should the main loop follow?

**Decision**: Simple while loop with command dispatch dictionary

**Pattern**:
```python
def main():
    display_welcome()
    handlers = {
        "1": handle_add_task,
        "2": handle_view_tasks,
        # ...
        "7": handle_exit,
    }
    while True:
        display_menu()
        choice = get_input()
        if choice in handlers:
            if handlers[choice]() == EXIT_SIGNAL:
                break
        else:
            display_invalid_choice()
```

**Rationale**:
- Simple and readable
- Easy to extend with new commands
- Handlers are independently testable
- No complex state machine needed

**Alternatives Considered**:
- State machine: Overkill for simple menu navigation
- Command pattern with objects: Unnecessary abstraction for this scale
- Recursive menu calls: Risk of stack overflow, harder to reason about

### R6: Output Formatting

**Question**: How should task lists be formatted for display?

**Decision**: Tabular format with fixed-width columns

**Format**:
```
ID    Status      Title
----  ----------  --------------------------------------------------
1     [ ]         Buy groceries
```

**Rationale**:
- Easy to scan visually
- Works in any terminal without special characters
- Status symbols `[ ]` and `[x]` are universally understood
- Title truncation with `...` handles long titles gracefully

**Alternatives Considered**:
- JSON output: Not human-readable for CLI, rejected
- Numbered list only: Loses status visibility, rejected
- Rich/colorful output: Requires external dependency, rejected for Phase I

## Technology Decisions

### No External Dependencies

**Decision**: Use only Python standard library

**Rationale**:
- Spec explicitly excludes external services
- Reduces setup complexity
- Ensures portability
- Appropriate for Phase I scope

**What This Means**:
- No `rich` for terminal formatting
- No `click` or `typer` for CLI framework
- No `pydantic` for validation (use dataclass + manual validation)
- No `pytest` plugins (but pytest itself is allowed for testing)

## Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Memory overflow with many tasks | Low | Medium | Document limitation, add warning at 1000 tasks |
| Unicode handling in titles | Medium | Low | Python 3 handles Unicode natively |
| Terminal compatibility | Low | Low | Use only ASCII characters in output |
