import pytest
from src.python.models import Book
from src.python.services.book_service import BookService

def test_create_and_get_book():
    service = BookService()
    book = Book(id=1, title="Test Book", author="Author")
    created = service.create_book(book)
    assert created == book
    assert service.get_book(1) == book

def test_create_duplicate_book():
    service = BookService()
    book = Book(id=1, title="Test Book", author="Author")
    service.create_book(book)
    with pytest.raises(ValueError):
        service.create_book(book)

def test_get_nonexistent_book():
    service = BookService()
    with pytest.raises(KeyError):
        service.get_book(999)

def test_update_book():
    service = BookService()
    book = Book(id=1, title="Test Book", author="Author")
    service.create_book(book)
    updated = Book(id=1, title="Updated Title", author="Author")
    result = service.update_book(1, updated)
    assert result == updated
    assert service.get_book(1) == updated

def test_update_nonexistent_book():
    service = BookService()
    book = Book(id=1, title="Test Book", author="Author")
    with pytest.raises(KeyError):
        service.update_book(1, book)

def test_delete_book():
    service = BookService()
    book = Book(id=1, title="Test Book", author="Author")
    service.create_book(book)
    service.delete_book(1)
    assert service.get_books() == []

def test_delete_nonexistent_book():
    service = BookService()
    with pytest.raises(KeyError):
        service.delete_book(999)
