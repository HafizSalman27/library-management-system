from admin import (
    admin_signup,
    admin_login,
    search_student,
    view_all_students,
    add_student,
    remove_student,
    update_student,
)
from book import add_new_book, remove_book, search_book, update_book, view_all_books
from student import student_signup, student_login, view_profile

def show_main_menu() -> str:
    """Show the first menu — Login or Sign Up."""
    print("\n=========================================")
    print("Welcome to the Library Management System")
    print("=========================================")
    print("1. Login")
    print("2. Sign Up")
    print("0. Exit")
    return input("Choose an option: ").strip()


def show_role_menu() -> str:
    """Show the role selection — Admin or Student."""
    print("\n--- Select Role ---")
    print("1. Admin")
    print("2. Student")
    return input("Choose your role: ").strip()

def handle_admin_dashboard() -> bool:
    """Show admin options after a successful login. Returns True if the program should exit."""
    while True:
        print("\n--- Admin Dashboard ---")
        print("1. View all students")
        print("2. Student Management")
        print("3. Book Management")
        print("4. Logout")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            view_all_students()
        elif choice == "2":
            # Handle student management options
            while True:
                print("\n--- Student Management ---")
                print("1. Add new student")
                print("2. Remove student")
                print("3. Update student")
                print("4. Search for a student") 
                print("5. Back to Dashboard")
                student_choice = input("Choose an option: ").strip()

                if student_choice == "1":
                    add_student()
                elif student_choice == "2":
                    remove_student()
                elif student_choice == "3":
                    update_student()
                elif student_choice == "4":
                    search_student()
                elif student_choice == "5":
                    break
                else:
                    print("Invalid option.")
        elif choice == "3":
            # Handle book management options
            while True:
                print("\n--- Book Management ---")
                print("1. Add new book")
                print("2. Remove book")
                print("3. Update book")
                print("4. View all books")
                print("5. Search for a book") 
                print("0. Back to Admin Dashboard")
                book_choice = input("Choose an option: ").strip()

                if book_choice == "1":
                    add_new_book()
                elif book_choice == "2":
                    remove_book()
                elif book_choice == "3":
                    update_book()
                elif book_choice == "4":
                    view_all_books()
                elif book_choice == "5":
                    search_book()
                elif book_choice == "0":   
                    break
                else:
                    print("Invalid option.")
        elif choice == "4":
            print("Logged out.")
            return False
        elif choice == "0":
            #print("Goodbye!")
            return True
        else:
            print("Invalid option.")

def handle_student_dashboard(student: dict) -> bool:
    """Show student options after a successful login. Returns True if the program should exit."""
    while True:
        print("\n--- Student Dashboard ---")
        print("1. View my profile")
        print("2. Search for a book")
        print("3. Logout")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            view_profile(student)
        elif choice == "2":
            search_book()
        elif choice == "3":
            print("Logged out.")
            return False
        elif choice == "0":
            #print("Goodbye!")
            return True
        else:
            print("Invalid option.")

def main() -> None:
    """
    Main loop — keeps the program running until the user exits.
    """
    while True:
        action = show_main_menu()

        if action == "0":
            print("Goodbye!")
            break

        elif action in ("1", "2"):
            role = show_role_menu()

            # --- Admin flow ---
            if role == "1":
                if action == "2":
                    admin_signup()
                    admin = admin_login()
                    if admin:
                        should_exit = handle_admin_dashboard()
                        if should_exit:
                            print("Goodbye!")
                            break
                elif action == "1":
                    admin = admin_login()
                    if admin:
                        should_exit = handle_admin_dashboard()
                        if should_exit:
                            print("Goodbye!")
                            break

            # --- Student flow ---
            elif role == "2":
                if action == "2":
                    student_signup()
                    student = student_login()
                    if student:
                        should_exit = handle_student_dashboard(student)
                        if should_exit:
                            print("Goodbye!")
                            break
                elif action == "1":
                    student = student_login()
                    if student:
                        should_exit = handle_student_dashboard(student)
                        if should_exit:
                            print("Goodbye!")
                            break

            else:
                print("Invalid role selected.")

        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()