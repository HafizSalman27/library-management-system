# Creating Sign Up and Login Function for Admin
from typing import Any

from storage import load_data, save_data

ADMINS_FILE = "admins.json"
STUDENTS_FILE = "students.json"


class AdminController:
    """Object-oriented controller for admin-related library operations."""

    def __init__(self, admins_file: str = ADMINS_FILE, students_file: str = STUDENTS_FILE) -> None:
        self.admins_file = admins_file
        self.students_file = students_file

    def _load_admins(self) -> list[dict[str, Any]]:
        return load_data(self.admins_file)

    def _save_admins(self, admins: list[dict[str, Any]]) -> None:
        save_data(self.admins_file, admins)

    def _load_students(self) -> list[dict[str, Any]]:
        return load_data(self.students_file)

    def _save_students(self, students: list[dict[str, Any]]) -> None:
        save_data(self.students_file, students)

    def admin_signup(self) -> None:
        """Register a new admin and save it to the admin data file."""
        print("\n--- Admin Sign Up ---")
        name = input("Enter your name: ").strip()
        email = input("Enter your email: ").strip()
        password = input("Enter your password: ").strip()

        admins = self._load_admins()
        if any(admin["email"] == email for admin in admins):
            print("An admin with this email already exists.")
            return

        admins.append({"name": name, "email": email, "password": password})
        self._save_admins(admins)
        print(f"Admin account created successfully! Welcome, {name}.")

    def admin_login(self) -> dict[str, Any] | None:
        """Log in as an admin using email and password."""
        print("\n--- Admin Login ---")
        email = input("Enter your email: ").strip()
        password = input("Enter your password: ").strip()

        for admin in self._load_admins():
            if admin["email"] == email and admin["password"] == password:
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
            withdrawn = student.get("books_withdrawn", 0)
            print(
                f"{index}. {student['name']}  |  Roll: {student['roll_number']}  |  "
                f"Books Withdrawn: {withdrawn}"
                f"  |  Department: {student.get('department', 'N/A')}  |  "
                f"Section: {student.get('section', 'N/A')}"
            )

    def add_student(self) -> None:
        """Add a new student record after validating the roll number."""
        print("\n--- Add New Student ---")
        roll_number = input("Enter roll number: ").strip()
        name = input("Enter name: ").strip()
        password = input("Enter password: ").strip()
        department = input("Enter department: ").strip()
        section = input("Enter section: ").strip()

        students = self._load_students()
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
        self._save_students(students)
        print(f"Student '{name}' added successfully.")

    def remove_student(self) -> None:
        """Remove a student and all their data by roll number."""
        print("\n--- Remove Student ---")
        roll_number = input("Enter roll number to remove: ").strip()

        students = self._load_students()
        remaining = [student for student in students if student.get("roll_number") != roll_number]

        if len(remaining) == len(students):
            print("No student found with that roll number.")
            return

        self._save_students(remaining)
        print(f"Student with roll number {roll_number} removed successfully.")

    def update_student(self) -> None:
        """Update a student's information while preserving existing values when blank is entered."""
        print("\n--- Update Student ---")
        roll_number = input("Enter roll number of student to update: ").strip()

        students = self._load_students()
        student = next((item for item in students if item.get("roll_number") == roll_number), None)
        if student is None:
            print("No student found with that roll number.")
            return

        print(f"Found student: {student['name']} (Roll: {student['roll_number']})")
        new_roll = input("New roll number (leave blank to keep): ").strip()
        new_name = input("New name (leave blank to keep): ").strip()
        new_password = input("New password (leave blank to keep): ").strip()
        new_department = input("New department (leave blank to keep): ").strip()
        new_section = input("New section (leave blank to keep): ").strip()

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
        print("\n--- Search Student ---")
        query = input("Enter roll number, name, department, or section to search: ").strip().lower()

        students = self._load_students()
        matches = [
            student
            for student in students
            if query in student.get("roll_number", "").lower()
            or query in student.get("name", "").lower()
            or query in student.get("department", "").lower()
            or query in student.get("section", "").lower()
        ]

        if not matches:
            print("No matching students found.")
            return

        print(f"\nFound {len(matches)} matching student(s):")
        for index, student in enumerate(matches, start=1):
            withdrawn = student.get("books_withdrawn", 0)
            print(
                f"{index}. {student['name']}  |  Roll: {student['roll_number']}  |  "
                f"Department: {student.get('department', 'N/A')}  |  "
                f"Section: {student.get('section', 'N/A')}  |  "
                f"Books Withdrawn: {withdrawn}"
            )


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