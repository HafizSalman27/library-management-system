from typing import Any, Callable

from admin import (
    add_student,
    admin_login,
    admin_signup,
    remove_student,
    search_student,
    update_student,
    view_all_students,
)
from book import add_new_book, remove_book, search_book, update_book, view_all_books
from helpers import show_menu
from student import student_login, student_signup, view_profile


def show_main_menu() -> str:
    """Show the first menu — Login or Sign Up."""
    print("\n=========================================")
    print("Welcome to the Library Management System")
    print("=========================================")
    return show_menu("Main Menu", [("1", "Login"), ("2", "Sign Up"), ("0", "Exit")])


def show_role_menu() -> str:
    """Show the role selection — Admin or Student."""
    return show_menu("Select Role", [("1", "Admin"), ("2", "Student")], "Choose your role: ")


def _run_menu(
    title: str, options: list[tuple[str, str]], actions: dict[str, Callable[[], bool | None]]
) -> None:
    """Run a simple menu loop using action handlers."""
    while True:
        choice = show_menu(title, options)
        action = actions.get(choice)
        if action is None:
            print("Invalid option.")
            continue
        if action():
            return


def run_student_management() -> None:
    """Handle student management actions inside the admin dashboard."""
    _run_menu(
        "Student Management",
        [
            ("1", "Add new student"),
            ("2", "Remove student"),
            ("3", "Update student"),
            ("4", "Search for a student"),
            ("5", "Back to Dashboard"),
        ],
        {
            "1": add_student,
            "2": remove_student,
            "3": update_student,
            "4": search_student,
            "5": lambda: True,
        },
    )


def run_book_management() -> None:
    """Handle book management actions inside the admin dashboard."""
    _run_menu(
        "Book Management",
        [
            ("1", "Add new book"),
            ("2", "Remove book"),
            ("3", "Update book"),
            ("4", "View all books"),
            ("5", "Search for a book"),
            ("0", "Back to Admin Dashboard"),
        ],
        {
            "1": add_new_book,
            "2": remove_book,
            "3": update_book,
            "4": view_all_books,
            "5": search_book,
            "0": lambda: True,
        },
    )


def handle_admin_dashboard() -> bool:
    """Show admin options after a successful login. Returns True if the program should exit."""
    while True:
        choice = show_menu(
            "Admin Dashboard",
            [
                ("1", "View all students"),
                ("2", "Student Management"),
                ("3", "Book Management"),
                ("4", "Logout"),
                ("0", "Exit"),
            ],
        )

        if choice == "1":
            view_all_students()
        elif choice == "2":
            run_student_management()
        elif choice == "3":
            run_book_management()
        elif choice == "4":
            print("Logged out.")
            return False
        elif choice == "0":
            return True
        else:
            print("Invalid option.")


def handle_student_dashboard(student: dict[str, Any]) -> bool:
    """Show student options after a successful login. Returns True if the program should exit."""
    while True:
        choice = show_menu(
            "Student Dashboard",
            [("1", "View my profile"), ("2", "Search for a book"), ("3", "Logout"), ("0", "Exit")],
        )

        if choice == "1":
            view_profile(student)
        elif choice == "2":
            search_book()
        elif choice == "3":
            print("Logged out.")
            return False
        elif choice == "0":
            return True
        else:
            print("Invalid option.")


def main() -> None:
    """Main loop — keeps the program running until the user exits."""
    while True:
        action = show_main_menu()
        if action == "0":
            print("Goodbye!")
            break

        if action not in {"1", "2"}:
            print("Invalid option. Please try again.")
            continue

        role = show_role_menu()
        if role == "1":
            if action == "2":
                admin_signup()
            admin = admin_login()
            if admin and handle_admin_dashboard():
                print("Goodbye!")
                break
        elif role == "2":
            if action == "2":
                student_signup()
            student = student_login()
            if student and handle_student_dashboard(student):
                print("Goodbye!")
                break
        else:
            print("Invalid role selected.")


if __name__ == "__main__":
    main()