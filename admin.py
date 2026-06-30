#Creating Sign Up and Login Function for Admin
from storage import load_data, save_data

ADMINS_FILE = "admins.json"
STUDENTS_FILE = "students.json"

def admin_signup() -> None:
    """
    Register a new admin.
    Saves name, email, and password into admins.json.
    """
    print("\n--- Admin Sign Up ---")
    name = input("Enter your name: ").strip()
    email = input("Enter your email: ").strip()
    password = input("Enter your password: ").strip()

    admins = load_data(ADMINS_FILE)

    # Check if email already exists
    for admin in admins:
        if admin["email"] == email:
            print("An admin with this email already exists.")
            return

    admins.append({
        "name": name,
        "email": email,
        "password": password
    })
    save_data(ADMINS_FILE, admins)
    print(f"Admin account created successfully! Welcome, {name}.")


def admin_login() -> dict | None:
    """
    Log in as an admin using email and password.
    Returns the admin dict if found, otherwise None.
    """
    print("\n--- Admin Login ---")
    email = input("Enter your email: ").strip()
    password = input("Enter your password: ").strip()

    admins = load_data(ADMINS_FILE)

    for admin in admins:
        if admin["email"] == email and admin["password"] == password:
            print(f"Login successful! Welcome back, {admin['name']}.")
            return admin

    print("Incorrect email or password.")
    return None


def view_all_students() -> None:
    """
    Display a list of all registered students.
    Only accessible after admin login.
    """
    students = load_data(STUDENTS_FILE)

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


def add_student() -> None:
    """
    Add a new student record (roll number, name, password).
    Validates uniqueness of roll number before saving.
    """
    print("\n--- Add New Student ---")
    roll_number = input("Enter roll number: ").strip()
    name = input("Enter name: ").strip()
    password = input("Enter password: ").strip()
    department = input("Enter department: ").strip()
    section = input("Enter section: ").strip()

    students = load_data(STUDENTS_FILE)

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
    print(f"Student '{name}' added successfully.")


def remove_student() -> None:
    """
    Remove a student and all their data by roll number.
    """
    print("\n--- Remove Student ---")
    roll_number = input("Enter roll number to remove: ").strip()

    students = load_data(STUDENTS_FILE)
    remaining = [s for s in students if s.get("roll_number") != roll_number]

    if len(remaining) == len(students):
        print("No student found with that roll number.")
        return

    save_data(STUDENTS_FILE, remaining)
    print(f"Student with roll number {roll_number} removed successfully.")


def update_student() -> None:
    """
    Update a student's roll number, name, or password.
    Leave input blank to keep the existing value.
    """
    print("\n--- Update Student ---")
    roll_number = input("Enter roll number of student to update: ").strip()

    students = load_data(STUDENTS_FILE)
    for student in students:
        if student.get("roll_number") == roll_number:
            print(f"Found student: {student['name']} (Roll: {student['roll_number']})")
            new_roll = input("New roll number (leave blank to keep): ").strip()
            new_name = input("New name (leave blank to keep): ").strip()
            new_password = input("New password (leave blank to keep): ").strip()
            new_department = input("New department (leave blank to keep): ").strip()
            new_section = input("New section (leave blank to keep): ").strip()

            # Validate roll number uniqueness if changed
            if new_roll and any(s.get("roll_number") == new_roll and s is not student for s in students):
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
            save_data(STUDENTS_FILE, students)
            print("Student updated successfully.")
            return

    print("No student found with that roll number.")

def search_student() -> None:
    """
    Search for a student by roll number, name, department, or section.
    Displays matching student records.
    """ 
    print("\n--- Search Student ---")
    query = input("Enter roll number, name, department, or section to search: ").strip().lower()

    students = load_data(STUDENTS_FILE)
    matches = [
        student for student in students
        if query in student.get("roll_number", "").lower() or
           query in student.get("name", "").lower() or
           query in student.get("department", "").lower() or
           query in student.get("section", "").lower()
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