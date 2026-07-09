from typing import Any

from base_controller import BaseController
from constants import BOOKS_FILE
from helpers import is_non_negative_integer, is_positive_integer, print_section, prompt_text


class BookController(BaseController):
    """Object-oriented controller for all book-related operations."""

    def __init__(self, books_file: str = BOOKS_FILE) -> None:
        super().__init__(books_file)
        self.books = self._load_data()

    def refresh_books(self) -> None:
        self.books = self._load_data()

    def _save_books(self) -> None:
        self._save_data(self.books)

    def _build_book_record(
        self, book_id: str, title: str, author: str, category: str, quantity: int
    ) -> dict[str, Any]:
        return {
            "book_id": book_id,
            "title": title,
            "author": author,
            "category": category,
            "quantity": quantity,
            "available": quantity > 0,
        }

    def _book_status(self, book: dict[str, Any]) -> tuple[str, Any]:
        quantity = book.get("quantity")
        if quantity is None:
            status = "Available" if book.get("available", True) else "Not Available"
            return status, "Unknown"
        status = "Available" if quantity > 0 else "Not Available"
        return status, quantity

    def _print_book_summary(self, book: dict[str, Any]) -> None:
        status, quantity = self._book_status(book)
        print(
            f"ID: {book.get('book_id', '-')}, "
            f"Title: {book.get('title', '-')}, "
            f"Author: {book.get('author', '-')}, "
            f"Category: {book.get('category', 'Unknown')}, "
            f"Quantity: {quantity}, "
            f"Status: {status}"
        )

    def add_new_book(self) -> None:
        """Add a new book to the library."""
        print_section("Add New Book")
        book_id = prompt_text("Enter book ID: ")
        title = prompt_text("Enter book title: ")
        author = prompt_text("Enter book author: ")
        category = prompt_text("Enter book category: ")
        quantity_text = prompt_text("Enter book quantity: ")

        if not category:
            print("Book category is required.")
            return
        if not is_positive_integer(quantity_text):
            print("Quantity must be a positive whole number.")
            return

        quantity = int(quantity_text)
        if self._find_record(self.books, "book_id", book_id) is not None:
            print("A book with this ID already exists.")
            return

        self.books.append(self._build_book_record(book_id, title, author, category, quantity))
        self._save_books()
        print(f"Book '{title}' added successfully!")

    def remove_book(self) -> None:
        """Remove a book from the library by its ID."""
        print_section("Remove Book")
        book_id = prompt_text("Enter book ID to remove: ")

        remaining_books, removed = self._remove_record(self.books, "book_id", book_id)
        if not removed:
            print("No book found with that ID.")
            return

        self.books = remaining_books
        self._save_books()
        print(f"Book with ID {book_id} removed successfully.")

    def update_book(self) -> None:
        """Update a book's title, author, category, or quantity."""
        self.refresh_books()

        print_section("Update Book")
        book_id = prompt_text("Enter book ID to update: ")

        for book in self.books:
            if book.get("book_id") == book_id:
                print(f"Found book: {book.get('title', 'Unknown')} by {book.get('author', 'Unknown')}")
                new_title = prompt_text("New title (leave blank to keep): ")
                new_author = prompt_text("New author (leave blank to keep): ")
                new_category = prompt_text("New category (leave blank to keep): ")
                new_quantity = prompt_text("New quantity (leave blank to keep): ")

                if new_title:
                    book["title"] = new_title
                if new_author:
                    book["author"] = new_author
                if new_category:
                    book["category"] = new_category
                if new_quantity:
                    if not is_non_negative_integer(new_quantity):
                        print("Quantity must be a non-negative whole number. Update cancelled.")
                        return
                    quantity = int(new_quantity)
                    book["quantity"] = quantity
                    book["available"] = quantity > 0

                self._save_books()
                print(f"Book with ID {book_id} updated successfully.")
                return

        print("No book found with that ID.")

    def view_all_books(self) -> None:
        """Display all books in the library with their details."""
        self.refresh_books()

        print_section("All Books in Library")
        if not self.books:
            print("No books available in the library.")
            return

        for book in self.books:
            self._print_book_summary(book)

    def search_book(self) -> None:
        """Search for a book by title/ID or by category."""
        self.refresh_books()

        print_section("Search for a Book")
        print("1. Search by Title / ID")
        print("2. Search by Category")
        choice = prompt_text("Choose search type: ")

        if choice == "1":
            search_term = prompt_text("Enter book title or ID to search: ").lower()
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
                    self._print_book_summary(book)
            else:
                print("No books found matching that search term.")

        elif choice == "2":
            category_search = prompt_text("Enter category to search: ").lower()
            if not category_search:
                print("Please enter a category.")
                return

            found_books = [
                book for book in self.books if book.get("category", "").strip().lower() == category_search
            ]

            print("\n--- Category Search Results ---")
            if found_books:
                for book in found_books:
                    self._print_book_summary(book)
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
