# Quickstart: Phase I - In-Memory Todo CLI

## Prerequisites

- Python 3.11 or higher
- No external dependencies required

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd Todo-app-phase-1
   ```

2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install development dependencies (for testing):
   ```bash
   pip install pytest
   ```

## Running the Application

From the repository root:

```bash
python -m src.main
```

Or directly:

```bash
python src/main.py
```

## Using the Application

### Main Menu

When you start the application, you'll see:

```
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

Enter your choice (1-7):
```

### Adding a Task

1. Select option `1`
2. Enter the task title when prompted
3. The system confirms the task was added with its ID

```
Enter your choice (1-7): 1
Enter task title: Buy groceries
Task added successfully! (ID: 1)
```

### Viewing Tasks

1. Select option `2`
2. All tasks are displayed in a table format

```
Enter your choice (1-7): 2

ID    Status      Title
----  ----------  --------------------------------------------------
1     [ ]         Buy groceries
2     [x]         Call mom
3     [ ]         Finish report
```

### Updating a Task

1. Select option `3`
2. Enter the task ID
3. Enter the new title

```
Enter your choice (1-7): 3
Enter task ID to update: 1
Enter new title: Buy groceries from Costco
Task #1 updated successfully!
```

### Deleting a Task

1. Select option `4`
2. Enter the task ID to delete

```
Enter your choice (1-7): 4
Enter task ID to delete: 2
Task #2 deleted successfully!
```

### Marking Tasks Complete/Incomplete

1. Select option `5` to mark complete or `6` to mark incomplete
2. Enter the task ID

```
Enter your choice (1-7): 5
Enter task ID to mark complete: 1
Task #1 marked as complete!
```

### Exiting

1. Select option `7`

```
Enter your choice (1-7): 7
Thank you for using Todo Application. Goodbye!
```

## Running Tests

From the repository root:

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/unit/test_task.py

# Run with coverage (requires pytest-cov)
pytest --cov=src
```

## Project Structure

```
src/
├── __init__.py
├── main.py              # Entry point
├── domain/
│   ├── __init__.py
│   └── task.py          # Task entity
├── application/
│   ├── __init__.py
│   └── task_service.py  # Business logic
├── infrastructure/
│   ├── __init__.py
│   └── task_repository.py
└── cli/
    ├── __init__.py
    ├── menu.py          # Menu display
    ├── handlers.py      # Command handlers
    └── formatters.py    # Output formatting

tests/
├── unit/
│   ├── test_task.py
│   └── test_task_service.py
└── integration/
    └── test_cli_workflows.py
```

## Error Handling

| Error | What Happened | What To Do |
|-------|---------------|------------|
| "Task title cannot be empty" | You entered nothing or only spaces | Enter a non-empty title |
| "No task found with ID X" | That task ID doesn't exist | Use "View All Tasks" to see valid IDs |
| "Please enter a valid numeric ID" | You entered text instead of a number | Enter a number (e.g., 1, 2, 3) |
| "Invalid choice" | Menu option not recognized | Enter a number between 1 and 7 |

## Limitations

- **No Persistence**: Tasks are lost when you exit the application
- **Single User**: Not designed for concurrent access
- **Memory Only**: Very large numbers of tasks may consume significant memory
