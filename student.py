# Creating Sign Up and Login Function for Student
from typing import Any

from base_controller import BaseController
from constants import STUDENTS_FILE
from helpers import ensure_student_defaults, print_section, prompt_text


class StudentController(BaseController):
    """Object-oriented controller for student-related operations."""

    def __init__(self, students_file: str = STUDENTS_FILE) -> None:
        super().__init__(students_file)

    def _load_students(self) -> list[dict[str, Any]]:
        return self._load_data()

    def _save_students(self, students: list[dict[str, Any]]) -> None:
        self._save_data(students)

    def normalize_students_data(self, students: list[dict[str, Any]]) -> bool:
        """Ensure every student record has the default fields required by the app."""
        updated = False
        for student in students:
            if "books_withdrawn" not in student:
                ensure_student_defaults(student)
                updated = True
        return updated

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

    def student_signup(self) -> None:
        """Register a new student and save their details."""
        print_section("Student Sign Up")
        roll_number = prompt_text("Enter your roll number: ")
        name = prompt_text("Enter your name: ")
        password = prompt_text("Enter your password: ")
        department = prompt_text("Enter your department: ")
        section = prompt_text("Enter your section: ")

        students = self._load_students()
        if self.normalize_students_data(students):
            self._save_students(students)

        if self._find_record(students, "roll_number", roll_number) is not None:
            print("A student with this roll number already exists.")
            return

        students.append(self._build_student_record(roll_number, name, password, department, section))
        self._save_students(students)
        print(f"Student account created successfully! Welcome, {name}.")

    def student_login(self) -> dict[str, Any] | None:
        """Log in as a student using roll number and password."""
        print_section("Student Login")
        roll_number = prompt_text("Enter your roll number: ")
        password = prompt_text("Enter your password: ")

        students = self._load_students()
        if self.normalize_students_data(students):
            self._save_students(students)

        student_record = self._find_record(students, "roll_number", roll_number)
        if student_record is None:
            print("With this roll number student is not registered yet.")
            return None

        if student_record.get("password") != password:
            print("Incorrect password.")
            return None

        print(f"Login successful! Welcome back, {student_record['name']}.")
        return student_record

    def view_profile(self, student: dict[str, Any]) -> None:
        """Display the logged-in student's profile information."""
        withdrawn = student.get("books_withdrawn", 0)

        print_section("Your Profile")
        print(f"Name             : {student['name']}")
        print(f"Roll Number      : {student['roll_number']}")
        print(f"Books Withdrawn  : {withdrawn}")
        print(f"Department       : {student.get('department', 'N/A')}")
        print(f"Section          : {student.get('section', 'N/A')}")


student_controller = StudentController()


def student_signup() -> None:
    student_controller.student_signup()


def student_login() -> dict[str, Any] | None:
    return student_controller.student_login()


def view_profile(student: dict[str, Any]) -> None:
    student_controller.view_profile(student)