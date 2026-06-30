from storage import load_data, save_data
books = load_data("books.json")

def add_new_book()-> None:
    """
    Add a new book to the library.
    Saves book ID, title, author, category, and quantity into books.json.
    """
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

    # Check if book ID already exists
    for book in books:
        if book["book_id"] == book_id:
            print("A book with this ID already exists.")
            return

    books.append({
        "book_id": book_id,
        "title": title,
        "author": author,
        "category": category,
        "quantity": quantity,
        "available": quantity > 0
    })
    save_data("books.json", books)
    print(f"Book '{title}' added successfully!")


# Remove a book from the library

def remove_book() -> None:
    """
    Remove a book from the library by its ID.
    """
    print("\n--- Remove Book ---")
    book_id = input("Enter book ID to remove: ").strip()

    remaining_books = [book for book in books if book.get("book_id") != book_id]

    if len(remaining_books) == len(books):
        print("No book found with that ID.")
        return

    save_data("books.json", remaining_books)
    print(f"Book with ID {book_id} removed successfully.")

# Update book details from the library   

def update_book() -> None:
    """
    Update a book's title, author, category, or quantity.
    Leave input blank to keep the existing value.
    """
    global books
    books = load_data("books.json")

    print("\n--- Update Book ---")
    book_id = input("Enter book ID to update: ").strip()

    for book in books:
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

            save_data("books.json", books)
            print(f"Book with ID {book_id} updated successfully.")
            return

    print("No book found with that ID.")

# View all books in the library

def view_all_books() -> None:
    """
    Display all books in the library with their details.
    """
    global books
    books = load_data("books.json")

    print("\n--- All Books in Library ---")
    if not books:
        print("No books available in the library.")
        return

    for book in books:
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

def search_book() -> None:
    """
    Search for a book by title/ID or by category.
    """
    global books
    books = load_data("books.json")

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
            book for book in books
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
            book for book in books
            if book.get("category", "").strip().lower() == category_search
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
