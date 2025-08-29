from fastapi import APIRouter, HTTPException
from typing import List
from src.python.models import Book
from src.python.services.book_service import BookService
import logging

logging.basicConfig(level=logging.INFO)

router = APIRouter()
book_service = BookService()

@router.post("/books/", response_model=Book)
def create_book(book: Book):
    """Create a new book in the catalog."""
    logging.info(f"Attempting to create book with ID {book.id}")
    try:
        created_book = book_service.create_book(book)
        logging.info(f"Book with ID {book.id} created successfully.")
        return created_book
    except ValueError:
        logging.warning(f"Book ID {book.id} already exists.")
        raise HTTPException(status_code=400, detail="Book ID already exists")

@router.get("/books/", response_model=List[Book])
def read_books():
    """Retrieve all books in the catalog."""
    logging.info("Retrieving all books.")
    return book_service.get_books()

@router.get("/books/{book_id}", response_model=Book)
def read_book(book_id: int):
    """Retrieve a book by its ID."""
    logging.info(f"Retrieving book with ID {book_id}.")
    try:
        return book_service.get_book(book_id)
    except KeyError:
        logging.warning(f"Book with ID {book_id} not found.")
        raise HTTPException(status_code=404, detail="Book not found")

@router.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, updated_book: Book):
    """Update an existing book by its ID."""
    logging.info(f"Updating book with ID {book_id}.")
    try:
        updated = book_service.update_book(book_id, updated_book)
        logging.info(f"Book with ID {book_id} updated successfully.")
        return updated
    except KeyError:
        logging.warning(f"Book with ID {book_id} not found for update.")
        raise HTTPException(status_code=404, detail="Book not found")

@router.delete("/books/{book_id}")
def delete_book(book_id: int):
    """Delete a book by its ID."""
    logging.info(f"Deleting book with ID {book_id}.")
    try:
        book_service.delete_book(book_id)
        logging.info(f"Book with ID {book_id} deleted successfully.")
        return {"message": "Book deleted successfully"}
    except KeyError:
        logging.warning(f"Book with ID {book_id} not found for deletion.")
        raise HTTPException(status_code=404, detail="Book not found")
