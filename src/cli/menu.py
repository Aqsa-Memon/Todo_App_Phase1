"""Menu display and input functions for the CLI.

This module handles all user interaction: displaying menus,
getting user input, and prompting for data.

References:
- plan.md § Menu Structure
- plan.md § D3: CLI Control Flow
"""

MENU_OPTIONS = """
Please select an option:

  1. Add Task
  2. View All Tasks
  3. Update Task
  4. Delete Task
  5. Mark Task Complete
  6. Mark Task Incomplete
  7. Exit

"""

WELCOME_BANNER = """
========================================
       TODO APPLICATION - Phase I
========================================
"""


def display_welcome() -> None:
    """Display the welcome banner on application startup.

    References:
        - plan.md § Menu Structure
        - spec.md § FR-012
    """
    print(WELCOME_BANNER)


def display_menu() -> None:
    """Display the main menu options.

    References:
        - plan.md § Menu Structure
        - spec.md § FR-001
    """
    print(MENU_OPTIONS)


def get_user_choice() -> str:
    """Prompt for and return the user's menu choice.

    Returns:
        The user's input string (untrimmed)
    """
    return input("Enter your choice (1-7): ")


def get_task_title() -> str:
    """Prompt for and return a task title.

    Returns:
        The user's input string (untrimmed - service will strip)
    """
    return input("Enter task title: ")


def get_task_id(prompt: str = "Enter task ID: ") -> int | None:
    """Prompt for and validate a numeric task ID.

    Args:
        prompt: The prompt message to display

    Returns:
        The parsed integer ID, or None if invalid input

    References:
        - plan.md § Error Messages (invalid ID format)
        - spec.md § Edge Cases
    """
    user_input = input(prompt)
    try:
        return int(user_input)
    except ValueError:
        return None


def display_invalid_choice() -> None:
    """Display error message for invalid menu selection.

    References:
        - plan.md § Error Messages
        - spec.md § Edge Cases
    """
    print("Invalid choice. Please enter a number between 1 and 7.")


def display_invalid_id() -> None:
    """Display error message for invalid ID format.

    References:
        - plan.md § Error Messages
    """
    print("Error: Please enter a valid numeric ID.")


def display_goodbye() -> None:
    """Display goodbye message on exit.

    References:
        - spec.md § US6
    """
    print("\nThank you for using Todo Application. Goodbye!")
