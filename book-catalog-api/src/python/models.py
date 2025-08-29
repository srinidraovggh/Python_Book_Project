from pydantic import BaseModel

class Book(BaseModel):
    """Represents a book in the catalog.
    
    Attributes:
        id (int): Unique identifier for the book.
        title (str): Title of the book.
        author (str): Author of the book.
    """
    id: int
    title: str
    author: str

# Example JSON request:
# {
#     "title": "The Great Gatsby",
#     "author": "F. Scott Fitzgerald"
# }

# Example JSON response:
# {
#     "id": 1,
#     "title": "The Great Gatsby",
#     "author": "F. Scott Fitzgerald"
# }