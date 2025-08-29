from fastapi import FastAPI, HTTPException, APIRouter
from typing import List
from .models import Book  # import from models.py
from fastapi import FastAPI
from .routes.book_routes import router

app = FastAPI()
app.include_router(router)

# Instructions to run the server
# To run the server, use the following command:
# uvicorn main:app --reload
# Visit http://127.0.0.1:8000/docs for the interactive API documentation.

# Example JSON request/response:
# Request to create a book:
# POST /books/
# {
#   "id": 1,
#   "title": "The Great Gatsby",
#   "author": "F. Scott Fitzgerald"
# }
# Response:
# {
#   "id": 1,
#   "title": "The Great Gatsby",
#   "author": "F. Scott Fitzgerald"
# }