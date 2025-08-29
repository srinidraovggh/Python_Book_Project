import pytest
from fastapi.testclient import TestClient
from src.python.main import app

@pytest.fixture
def client():
    # setup code
    yield TestClient(app)
    # teardown code

def setup_function():
    # Reset the in-memory books dictionary before each test
    app.books.clear() if hasattr(app, 'books') else None
    # For module-level books dict
    import src.python.main as main_mod
    main_mod.books.clear()

def test_create_book(client):
    response = client.post("/books/", json={"id": 1, "title": "1984", "author": "George Orwell"})
    assert response.status_code == 200
    assert response.json() == {"id": 1, "title": "1984", "author": "George Orwell"}

def test_create_book_missing_fields(client):
    response = client.post("/books/", json={"id": 2, "title": "Brave New World"})
    assert response.status_code == 422

def test_create_book_duplicate_id(client):
    client.post("/books/", json={"id": 1, "title": "1984", "author": "George Orwell"})
    response = client.post("/books/", json={"id": 1, "title": "Animal Farm", "author": "George Orwell"})
    assert response.status_code == 400
    assert response.json()["detail"] == "Book ID already exists"

def test_read_books(client):
    client.post("/books/", json={"id": 1, "title": "1984", "author": "George Orwell"})
    client.post("/books/", json={"id": 2, "title": "Brave New World", "author": "Aldous Huxley"})
    response = client.get("/books/")
    assert response.status_code == 200
    assert len(response.json()) == 2

def test_read_book(client):
    client.post("/books/", json={"id": 1, "title": "1984", "author": "George Orwell"})
    response = client.get("/books/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "title": "1984", "author": "George Orwell"}

def test_read_nonexistent_book(client):
    response = client.get("/books/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Book not found"

def test_update_book(client):
    client.post("/books/", json={"id": 1, "title": "1984", "author": "George Orwell"})
    response = client.put("/books/1", json={"id": 1, "title": "Nineteen Eighty-Four", "author": "George Orwell"})
    assert response.status_code == 200
    assert response.json() == {"id": 1, "title": "Nineteen Eighty-Four", "author": "George Orwell"}

def test_update_nonexistent_book(client):
    response = client.put("/books/999", json={"id": 999, "title": "Unknown", "author": "Nobody"})
    assert response.status_code == 404
    assert response.json()["detail"] == "Book not found"

def test_delete_book(client):
    client.post("/books/", json={"id": 1, "title": "1984", "author": "George Orwell"})
    response = client.delete("/books/1")
    assert response.status_code == 200
    assert response.json()["message"] == "Book deleted successfully"

def test_delete_nonexistent_book(client):
    response = client.delete("/books/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Book not found"