from typing import Any

from storage import load_data, save_data


class BookController:
    """Object-oriented controller for all book-related operations."""

    def __init__(self, books_file: str = "books.json") -> None:
        self.books_file = books_file
        self.books = load_data(self.books_file)

    def refresh_books(self) -> None:
        self.books = load_data(self.books_file)

    def _save_books(self) -> None:
        save_data(self.books_file, self.books)

    def add_new_book(self) -> None:
        """Add a new book to the library."""
        print("\n--- Add New Book ---")
        book_id = input("Enter book ID: ").strip()
        title = input("Enter book title: ").strip()
        author = input("Enter book author: ").strip()
        category = input("Enter book category: ").strip()
        quantity_text = input("Enter book quantity: ").strip()

        if not category:
            print("Book category is required.")
            return
        if not quantity_text.isdigit():
            print("Quantity must be a whole number.")
            return

        quantity = int(quantity_text)
        if quantity < 1:
            print("Quantity must be at least 1.")
            return
        if any(book["book_id"] == book_id for book in self.books):
            print("A book with this ID already exists.")
            return

        self.books.append(
            {
                "book_id": book_id,
                "title": title,
                "author": author,
                "category": category,
                "quantity": quantity,
                "available": quantity > 0,
            }
        )
        self._save_books()
        print(f"Book '{title}' added successfully!")

    def remove_book(self) -> None:
        """Remove a book from the library by its ID."""
        print("\n--- Remove Book ---")
        book_id = input("Enter book ID to remove: ").strip()

        remaining_books = [book for book in self.books if book.get("book_id") != book_id]
        if len(remaining_books) == len(self.books):
            print("No book found with that ID.")
            return

        self.books = remaining_books
        self._save_books()
        print(f"Book with ID {book_id} removed successfully.")

    def update_book(self) -> None:
        """Update a book's title, author, category, or quantity."""
        self.refresh_books()

        print("\n--- Update Book ---")
        book_id = input("Enter book ID to update: ").strip()

        for book in self.books:
            if book.get("book_id") == book_id:
                print(f"Found book: {book.get('title', 'Unknown')} by {book.get('author', 'Unknown')}")
                new_title = input("New title (leave blank to keep): ").strip()
                new_author = input("New author (leave blank to keep): ").strip()
                new_category = input("New category (leave blank to keep): ").strip()
                new_quantity = input("New quantity (leave blank to keep): ").strip()

                if new_title:
                    book["title"] = new_title
                if new_author:
                    book["author"] = new_author
                if new_category:
                    book["category"] = new_category
                if new_quantity:
                    if not new_quantity.isdigit():
                        print("Quantity must be a whole number. Update cancelled.")
                        return
                    quantity = int(new_quantity)
                    if quantity < 0:
                        print("Quantity cannot be negative. Update cancelled.")
                        return
                    book["quantity"] = quantity
                    book["available"] = quantity > 0

                self._save_books()
                print(f"Book with ID {book_id} updated successfully.")
                return

        print("No book found with that ID.")

    def view_all_books(self) -> None:
        """Display all books in the library with their details."""
        self.refresh_books()

        print("\n--- All Books in Library ---")
        if not self.books:
            print("No books available in the library.")
            return

        for book in self.books:
            quantity = book.get("quantity")
            if quantity is None:
                status = "Available" if book.get("available", True) else "Not Available"
                quantity_display = "Unknown"
            else:
                status = "Available" if quantity > 0 else "Not Available"
                quantity_display = quantity

            print(
                f"ID: {book.get('book_id', '-')}, "
                f"Title: {book.get('title', '-')}, "
                f"Author: {book.get('author', '-')}, "
                f"Category: {book.get('category', 'Unknown')}, "
                f"Quantity: {quantity_display}, "
                f"Status: {status}"
            )

    def search_book(self) -> None:
        """Search for a book by title/ID or by category."""
        self.refresh_books()

        print("\n--- Search for a Book ---")
        print("1. Search by Title / ID")
        print("2. Search by Category")
        choice = input("Choose search type: ").strip()

        if choice == "1":
            search_term = input("Enter book title or ID to search: ").strip().lower()
            if not search_term:
                print("Please enter a search term.")
                return

            found_books = [
                book
                for book in self.books
                if search_term in book.get("title", "").lower()
                or search_term == book.get("book_id", "").lower()
            ]

            print("\n--- Search Results ---")
            if found_books:
                for book in found_books:
                    quantity = book.get("quantity")
                    status = "Available" if quantity is None or quantity > 0 else "Not Available"
                    print(
                        f"ID: {book.get('book_id', '-')}, "
                        f"Title: {book.get('title', '-')}, "
                        f"Author: {book.get('author', '-')}, "
                        f"Category: {book.get('category', 'Unknown')}, "
                        f"Quantity: {quantity if quantity is not None else 'Unknown'}, "
                        f"Status: {status}"
                    )
            else:
                print("No books found matching that search term.")

        elif choice == "2":
            category_search = input("Enter category to search: ").strip().lower()
            if not category_search:
                print("Please enter a category.")
                return

            found_books = [
                book for book in self.books if book.get("category", "").strip().lower() == category_search
            ]

            print("\n--- Category Search Results ---")
            if found_books:
                for book in found_books:
                    quantity = book.get("quantity", 0)
                    print(
                        f"Title: {book.get('title', '-')}, "
                        f"Author: {book.get('author', '-')}, "
                        f"Available quantity: {quantity}"
                    )
            else:
                print("No books found in this category.")

        else:
            print("Invalid search option.")


book_controller = BookController()


def add_new_book() -> None:
    book_controller.add_new_book()


def remove_book() -> None:
    book_controller.remove_book()


def update_book() -> None:
    book_controller.update_book()


def view_all_books() -> None:
    book_controller.view_all_books()


def search_book() -> None:
    book_controller.search_book()
