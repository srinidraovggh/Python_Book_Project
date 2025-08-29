from typing import Dict, List
from src.python.models import Book

class BookService:
    """Service class for managing books in the catalog."""
    def __init__(self):
        self.books: Dict[int, Book] = {}

    def create_book(self, book: Book) -> Book:
        if book.id in self.books:
            raise ValueError("Book ID already exists")
        self.books[book.id] = book
        return book

    def get_books(self) -> List[Book]:
        return list(self.books.values())

    def get_book(self, book_id: int) -> Book:
        if book_id not in self.books:
            raise KeyError("Book not found")
        return self.books[book_id]

    def update_book(self, book_id: int, updated_book: Book) -> Book:
        if book_id not in self.books:
            raise KeyError("Book not found")
        self.books[book_id] = updated_book
        return updated_book

    def delete_book(self, book_id: int) -> None:
        if book_id not in self.books:
            raise KeyError("Book not found")
        del self.books[book_id]
