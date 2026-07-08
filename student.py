# Creating Sign Up and Login Function for Student
from typing import Any

from storage import load_data, save_data

STUDENTS_FILE = "students.json"


class StudentController:
    """Object-oriented controller for student-related operations."""

    def __init__(self, students_file: str = STUDENTS_FILE) -> None:
        self.students_file = students_file

    def normalize_students_data(self, students: list[dict[str, Any]]) -> bool:
        """Ensure every student record has a books_withdrawn field."""
        updated = False
        for student in students:
            if "books_withdrawn" not in student:
                student["books_withdrawn"] = 0
                updated = True
        return updated

    def student_signup(self) -> None:
        """Register a new student and save their details."""
        print("\n--- Student Sign Up ---")
        roll_number = input("Enter your roll number: ").strip()
        name = input("Enter your name: ").strip()
        password = input("Enter your password: ").strip()
        department = input("Enter your department: ").strip()
        section = input("Enter your section: ").strip()

        students = load_data(self.students_file)
        if self.normalize_students_data(students):
            save_data(self.students_file, students)

        if any(student["roll_number"] == roll_number for student in students):
            print("A student with this roll number already exists.")
            return

        students.append(
            {
                "roll_number": roll_number,
                "name": name,
                "password": password,
                "books_withdrawn": 0,
                "department": department,
                "section": section,
            }
        )
        save_data(self.students_file, students)
        print(f"Student account created successfully! Welcome, {name}.")

    def student_login(self) -> dict[str, Any] | None:
        """Log in as a student using roll number and password."""
        print("\n--- Student Login ---")
        roll_number = input("Enter your roll number: ").strip()
        password = input("Enter your password: ").strip()

        students = load_data(self.students_file)
        if self.normalize_students_data(students):
            save_data(self.students_file, students)

        student_record = next((student for student in students if student["roll_number"] == roll_number), None)
        if student_record is None:
            print("With this roll number student is not registered yet.")
            return None

        if student_record["password"] != password:
            print("Incorrect password.")
            return None

        print(f"Login successful! Welcome back, {student_record['name']}.")
        return student_record

    def view_profile(self, student: dict[str, Any]) -> None:
        """Display the logged-in student's profile information."""
        withdrawn = student.get("books_withdrawn", 0)

        print("\n--- Your Profile ---")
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