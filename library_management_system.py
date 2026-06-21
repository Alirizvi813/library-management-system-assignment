"""Python Library Management System - Lesson 3 Assignment."""


# --------------------------------------------------------------------------------

# Install requests if it is not already available in the environment.
# In Google Colab, requests is usually already installed.
try:
    import requests
    print("requests library is already installed.")
except ImportError:
    !pip install requests
    import requests
    print("requests library installed successfully.")

import pickle
import sqlite3
from pathlib import Path

print("All required libraries imported successfully.")

# --------------------------------------------------------------------------------

# Basic data types used in a library system

book_title = "Python Programming"
book_quantity = 5
book_price = 29.99
is_available = True

print(f"Book: {book_title}")
print(f"Quantity: {book_quantity}")
print(f"Price: ${book_price}")
print(f"Available: {is_available}")

# --------------------------------------------------------------------------------

# Initial list of books
books = ["Python Basics", "Advanced Python", "Data Science with Python"]

# Add two more books to the list
books.append("Machine Learning with Python")
books.insert(1, "AI for Beginners")

print("Updated book list:")
print(books)

# --------------------------------------------------------------------------------

print("Available books:")

# Print books with their index numbers
for index in range(len(books)):
    print(f"{index}: {books[index]}")

# --------------------------------------------------------------------------------

# Simulated user input for reproducible notebook execution
new_book = "Deep Learning Fundamentals"

# Handle edge case: avoid adding blank titles
if new_book.strip():
    books.append(new_book.strip())
    print(f"'{new_book}' added successfully.")
else:
    print("Book title cannot be empty.")

print("Updated book list:")
print(books)

# --------------------------------------------------------------------------------

def check_availability(book_name):
    """
    Check whether a book is available in the library.

    Args:
        book_name (str): Name of the book to search.

    Returns:
        bool: True if available, False otherwise.
    """
    try:
        if not isinstance(book_name, str) or not book_name.strip():
            return False

        normalized_books = [book.lower() for book in books]
        return book_name.strip().lower() in normalized_books

    except Exception as error:
        print(f"Error checking availability: {error}")
        return False


# Test the function
print(f"Is 'Python Basics' available? {check_availability('Python Basics')}")
print(f"Is 'Unknown Book' available? {check_availability('Unknown Book')}")
print(f"Is blank input available? {check_availability('')}")

# --------------------------------------------------------------------------------

def save_books_to_file(filename):
    """
    Save books to a text file, one book per line.
    """
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for book in books:
                file.write(f"{book}\n")
        print(f"Books saved successfully to {filename}.")
    except IOError as error:
        print(f"File saving error: {error}")


def read_books_from_file(filename):
    """
    Read books from a text file and return them as a list.
    """
    try:
        file_path = Path(filename)

        if not file_path.exists():
            print(f"File not found: {filename}")
            return []

        with open(filename, "r", encoding="utf-8") as file:
            loaded_books = [line.strip() for line in file if line.strip()]

        return loaded_books

    except IOError as error:
        print(f"File reading error: {error}")
        return []


# Test file I/O
save_books_to_file("books.txt")
books_from_file = read_books_from_file("books.txt")

print("Books loaded from text file:")
for book in books_from_file:
    print("-", book)

# --------------------------------------------------------------------------------

def save_books_pickle(filename):
    """
    Save the books list using Pickle serialization.
    """
    try:
        with open(filename, "wb") as file:
            pickle.dump(books, file)
        print(f"Books saved successfully to {filename}.")
    except (pickle.PickleError, IOError) as error:
        print(f"Pickle saving error: {error}")


def load_books_pickle(filename):
    """
    Load books from a Pickle file.
    """
    try:
        file_path = Path(filename)

        if not file_path.exists():
            print(f"Pickle file not found: {filename}")
            return []

        with open(filename, "rb") as file:
            loaded_books = pickle.load(file)

        if isinstance(loaded_books, list):
            return loaded_books
        else:
            print("Invalid pickle data format.")
            return []

    except (pickle.PickleError, IOError, EOFError) as error:
        print(f"Pickle loading error: {error}")
        return []


# Test pickle functions
save_books_pickle("books.pkl")
print("Books loaded from pickle:")
print(load_books_pickle("books.pkl"))

# --------------------------------------------------------------------------------

def create_books_table():
    """
    Create a books table if it does not already exist.
    """
    try:
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK(quantity >= 0)
            )
        """)

        conn.commit()
        print("Books table created or already exists.")

    except sqlite3.Error as error:
        print(f"Database table creation error: {error}")

    finally:
        if "conn" in locals():
            conn.close()


def add_book_to_db(title, quantity):
    """
    Add a book to the SQLite database.
    """
    try:
        if not isinstance(title, str) or not title.strip():
            print("Invalid book title. Book title cannot be empty.")
            return

        if not isinstance(quantity, int) or quantity < 0:
            print("Invalid quantity. Quantity must be a non-negative integer.")
            return

        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO books (title, quantity) VALUES (?, ?)",
            (title.strip(), quantity)
        )

        conn.commit()
        print(f"Book '{title}' with quantity {quantity} added to database.")

    except sqlite3.Error as error:
        print(f"Database insert error: {error}")

    finally:
        if "conn" in locals():
            conn.close()


def display_books_from_db():
    """
    Display all books stored in the SQLite database.
    """
    try:
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()

        cursor.execute("SELECT id, title, quantity FROM books")
        rows = cursor.fetchall()

        print("Books in database:")
        for row in rows:
            print(row)

    except sqlite3.Error as error:
        print(f"Database read error: {error}")

    finally:
        if "conn" in locals():
            conn.close()


# Test database functions
create_books_table()
add_book_to_db("Python for Beginners", 10)
add_book_to_db("AI for Beginners", 7)
add_book_to_db("Data Science with Python", 4)

display_books_from_db()

# --------------------------------------------------------------------------------

def remove_book(book_name):
    """
    Remove a book from the library list by title.
    """
    try:
        if not isinstance(book_name, str) or not book_name.strip():
            print("Invalid book title.")
            return False

        for book in books:
            if book.lower() == book_name.strip().lower():
                books.remove(book)
                print(f"'{book}' removed successfully.")
                return True

        print(f"'{book_name}' was not found in the library.")
        return False

    except Exception as error:
        print(f"Error removing book: {error}")
        return False


# Test remove function
remove_book("Advanced Python")

print("Book list after removal:")
print(books)

# --------------------------------------------------------------------------------

def get_python_repos():
    """
    Fetch the top 5 Python repositories from GitHub API.

    Returns:
        list: Repository names, or a fallback message if the request fails.
    """
    url = "https://api.github.com/search/repositories"
    params = {"q": "language:python", "sort": "stars", "order": "desc"}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        repos = [repo["name"] for repo in data.get("items", [])[:5]]

        if repos:
            return repos
        else:
            return ["No repositories found."]

    except requests.exceptions.RequestException as error:
        return [f"API request failed: {error}"]


# Test API function
print("Top 5 Python repositories on GitHub:")
for repo in get_python_repos():
    print("-", repo)

# --------------------------------------------------------------------------------

print("Library Management System operations completed successfully.")
print("\nFinal book list:")
for index, book in enumerate(books):
    print(f"{index}: {book}")

print("\nAvailability test:")
print("Python Basics:", check_availability("Python Basics"))

print("\nText file test:")
print(read_books_from_file("books.txt"))

print("\nPickle test:")
print(load_books_pickle("books.pkl"))

print("\nDatabase test:")
display_books_from_db()