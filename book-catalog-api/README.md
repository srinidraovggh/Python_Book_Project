# Book Catalog API

## Overview
The Book Catalog API is a web service built using FastAPI that allows users to manage a catalog of books. It provides endpoints for creating, reading, updating, and deleting book entries.

## Project Structure
```
book-catalog-api
├── src
│   └── python
│       ├── main.py          # FastAPI application entry point
│       └── models.py        # Pydantic models for data validation
├── tests
│   └── test_book_api.py     # Test cases for the API
└── README.md                 # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd book-catalog-api
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```
   pip install fastapi uvicorn pydantic pytest
   ```

## Running the Server

To run the FastAPI application, use the following command:
```
uvicorn src.python.main:app --reload
```
- The `--reload` flag enables auto-reload for development.

## API Endpoints

- **GET /books**: Retrieve a list of all books.
- **POST /books**: Add a new book.
  - Request Body Example:
    ```json
    {
      "title": "Book Title",
      "author": "Author Name"
    }
    ```
- **GET /books/{id}**: Retrieve a book by its ID.
- **PUT /books/{id}**: Update a book by its ID.
  - Request Body Example:
    ```json
    {
      "title": "Updated Book Title",
      "author": "Updated Author Name"
    }
    ```
- **DELETE /books/{id}**: Delete a book by its ID.

## Running Tests

To run the test cases, use the following command:
```
pytest tests/test_book_api.py
```

## License
This project is licensed under the MIT License.