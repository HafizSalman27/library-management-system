#Creating Sign Up and Login Function for Student
from storage import load_data, save_data

STUDENTS_FILE = "students.json"

def normalize_students_data(students: list) -> bool:
    """Ensure every student record has a books_withdrawn field."""
    updated = False
    for student in students:
        if "books_withdrawn" not in student:
            student["books_withdrawn"] = 0
            updated = True
    return updated


def student_signup() -> None:
    """
    Register a new student.
    Saves roll number, name, password, and default withdrawal count into students.json.
    """
    print("\n--- Student Sign Up ---")
    roll_number = input("Enter your roll number: ").strip()
    name = input("Enter your name: ").strip()
    password = input("Enter your password: ").strip()
    department = input("Enter your department: ").strip()
    section = input("Enter your section: ").strip()

    students = load_data(STUDENTS_FILE)
    if normalize_students_data(students):
        save_data(STUDENTS_FILE, students)

    # Check if roll number already exists
    for student in students:
        if student["roll_number"] == roll_number:
            print("A student with this roll number already exists.")
            return

    students.append({
        "roll_number": roll_number,
        "name": name,
        "password": password,
        "books_withdrawn": 0,
        "department": department,
        "section": section
    })
    save_data(STUDENTS_FILE, students)
    print(f"Student account created successfully! Welcome, {name}.")


def student_login() -> dict | None:
    """
    Log in as a student using roll number and password.
    Returns the student dict if found, otherwise None.
    """
    print("\n--- Student Login ---")
    roll_number = input("Enter your roll number: ").strip()
    password = input("Enter your password: ").strip()

    students = load_data(STUDENTS_FILE)
    if normalize_students_data(students):
        save_data(STUDENTS_FILE, students)

    student_record = None
    for student in students:
        if student["roll_number"] == roll_number:
            student_record = student
            break

    if student_record is None:
        print("With this roll number student is not registered yet.")
        return None

    if student_record["password"] != password:
        print("Incorrect password.")
        return None

    print(f"Login successful! Welcome back, {student_record['name']}.")
    return student_record


def view_profile(student: dict) -> None:
    """
    Display the logged-in student's profile information.
    """
    withdrawn = student.get("books_withdrawn", 0)

    print("\n--- Your Profile ---")
    print(f"Name             : {student['name']}")
    print(f"Roll Number      : {student['roll_number']}")
    print(f"Books Withdrawn  : {withdrawn}")
    print(f"Department       : {student.get('department', 'N/A')}")
    print(f"Section          : {student.get('section', 'N/A')}")