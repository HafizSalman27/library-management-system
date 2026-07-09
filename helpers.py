"""Small reusable helpers for console input and common UI formatting."""

from typing import Any

from constants import DEFAULT_STUDENT_FIELDS


def print_section(title: str) -> None:
    """Print a simple section header."""
    print(f"\n--- {title} ---")


def prompt_text(prompt: str) -> str:
    """Read input text from the user."""
    return input(prompt).strip()


def get_choice(prompt: str, valid_options: set[str] | None = None) -> str:
    """Read a menu choice and keep prompting until it is valid."""
    while True:
        choice = prompt_text(prompt)
        if valid_options is None or choice in valid_options:
            return choice
        print("Invalid option.")


def show_menu(title: str, options: list[tuple[str, str]], prompt: str = "Choose an option: ") -> str:
    """Display a simple menu and return the selected choice."""
    print_section(title)
    for key, label in options:
        print(f"{key}. {label}")
    return get_choice(prompt)


def is_positive_integer(value: str) -> bool:
    """Return True when the input is a positive whole number."""
    return value.isdigit() and int(value) >= 1


def is_non_negative_integer(value: str) -> bool:
    """Return True when the input is a non-negative whole number."""
    return value.isdigit() and int(value) >= 0


def ensure_student_defaults(student: dict[str, Any]) -> None:
    """Ensure a student record has the default fields required by the app."""
    for field, default_value in DEFAULT_STUDENT_FIELDS.items():
        if field not in student:
            student[field] = default_value
