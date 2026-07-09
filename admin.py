# Creating Sign Up and Login Function for Admin
from typing import Any

from base_controller import BaseController
from constants import ADMINS_FILE, STUDENTS_FILE
from helpers import ensure_student_defaults, print_section, prompt_text
from storage import load_data, save_data


class AdminController(BaseController):
    """Object-oriented controller for admin-related library operations."""

    def __init__(self, admins_file: str = ADMINS_FILE, students_file: str = STUDENTS_FILE) -> None:
        super().__init__(admins_file)
        self.students_file = students_file

    def _load_admins(self) -> list[dict[str, Any]]:
        return self._load_data()

    def _save_admins(self, admins: list[dict[str, Any]]) -> None:
        self._save_data(admins)

    def _load_students(self) -> list[dict[str, Any]]:
        return load_data(self.students_file)

    def _save_students(self, students: list[dict[str, Any]]) -> None:
        save_data(self.students_file, students)

    def _normalize_students(self, students: list[dict[str, Any]]) -> None:
        for student in students:
            ensure_student_defaults(student)

    def _build_student_record(
        self, roll_number: str, name: str, password: str, department: str, section: str
    ) -> dict[str, Any]:
        return {
            "roll_number": roll_number,
            "name": name,
            "password": password,
            "books_withdrawn": 0,
            "department": department,
            "section": section,
        }

    def _print_student_summary(self, student: dict[str, Any], index: int | None = None) -> None:
        withdrawn = student.get("books_withdrawn", 0)
        prefix = f"{index}. " if index is not None else ""
        print(
            f"{prefix}{student['name']}  |  Roll: {student['roll_number']}  |  "
            f"Books Withdrawn: {withdrawn}"
            f"  |  Department: {student.get('department', 'N/A')}  |  "
            f"Section: {student.get('section', 'N/A')}"
        )

    def admin_signup(self) -> None:
        """Register a new admin and save it to the admin data file."""
        print_section("Admin Sign Up")
        name = prompt_text("Enter your name: ")
        email = prompt_text("Enter your email: ")
        password = prompt_text("Enter your password: ")

        admins = self._load_admins()
        if any(admin.get("email") == email for admin in admins):
            print("An admin with this email already exists.")
            return

        admins.append({"name": name, "email": email, "password": password})
        self._save_admins(admins)
        print(f"Admin account created successfully! Welcome, {name}.")

    def admin_login(self) -> dict[str, Any] | None:
        """Log in as an admin using email and password."""
        print_section("Admin Login")
        email = prompt_text("Enter your email: ")
        password = prompt_text("Enter your password: ")

        for admin in self._load_admins():
            if admin.get("email") == email and admin.get("password") == password:
                print(f"Login successful! Welcome back, {admin['name']}.")
                return admin

        print("Incorrect email or password.")
        return None

    def view_all_students(self) -> None:
        """Display a list of all registered students."""
        students = self._load_students()
        if not students:
            print("\nNo students registered yet.")
            return

        print("\n--- All Students ---")
        for index, student in enumerate(students, start=1):
            self._print_student_summary(student, index)

    def add_student(self) -> None:
        """Add a new student record after validating the roll number."""
        print_section("Add New Student")
        roll_number = prompt_text("Enter roll number: ")
        name = prompt_text("Enter name: ")
        password = prompt_text("Enter password: ")
        department = prompt_text("Enter department: ")
        section = prompt_text("Enter section: ")

        students = self._load_students()
        self._normalize_students(students)
        if self._find_record(students, "roll_number", roll_number) is not None:
            print("A student with this roll number already exists.")
            return

        students.append(self._build_student_record(roll_number, name, password, department, section))
        self._save_students(students)
        print(f"Student '{name}' added successfully.")

    def remove_student(self) -> None:
        """Remove a student and all their data by roll number."""
        print_section("Remove Student")
        roll_number = prompt_text("Enter roll number to remove: ")

        students = self._load_students()
        remaining, removed = self._remove_record(students, "roll_number", roll_number)
        if not removed:
            print("No student found with that roll number.")
            return

        self._save_students(remaining)
        print(f"Student with roll number {roll_number} removed successfully.")

    def update_student(self) -> None:
        """Update a student's information while preserving existing values when blank is entered."""
        print_section("Update Student")
        roll_number = prompt_text("Enter roll number of student to update: ")

        students = self._load_students()
        student = self._find_record(students, "roll_number", roll_number)
        if student is None:
            print("No student found with that roll number.")
            return

        print(f"Found student: {student['name']} (Roll: {student['roll_number']})")
        new_roll = prompt_text("New roll number (leave blank to keep): ")
        new_name = prompt_text("New name (leave blank to keep): ")
        new_password = prompt_text("New password (leave blank to keep): ")
        new_department = prompt_text("New department (leave blank to keep): ")
        new_section = prompt_text("New section (leave blank to keep): ")

        if new_roll and any(
            other.get("roll_number") == new_roll and other is not student for other in students
        ):
            print("Another student already has that roll number. Update cancelled.")
            return

        if new_roll:
            student["roll_number"] = new_roll
        if new_name:
            student["name"] = new_name
        if new_password:
            student["password"] = new_password
        if new_department:
            student["department"] = new_department
        if new_section:
            student["section"] = new_section

        self._save_students(students)
        print("Student updated successfully.")

    def search_student(self) -> None:
        """Search for a student by roll number, name, department, or section."""
        print_section("Search Student")
        query = prompt_text("Enter roll number, name, department, or section to search: ").lower()

        students = self._load_students()
        matches = [
            student
            for student in students
            if query in str(student.get("roll_number", "")).lower()
            or query in str(student.get("name", "")).lower()
            or query in str(student.get("department", "")).lower()
            or query in str(student.get("section", "")).lower()
        ]

        if not matches:
            print("No matching students found.")
            return

        print(f"\nFound {len(matches)} matching student(s):")
        for index, student in enumerate(matches, start=1):
            self._print_student_summary(student, index)


admin_controller = AdminController()


def admin_signup() -> None:
    admin_controller.admin_signup()


def admin_login() -> dict[str, Any] | None:
    return admin_controller.admin_login()


def view_all_students() -> None:
    admin_controller.view_all_students()


def add_student() -> None:
    admin_controller.add_student()


def remove_student() -> None:
    admin_controller.remove_student()


def update_student() -> None:
    admin_controller.update_student()


def search_student() -> None:
    admin_controller.search_student()