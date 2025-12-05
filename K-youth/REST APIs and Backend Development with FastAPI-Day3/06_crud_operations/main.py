# 06_crud_operations/main.py
# Complete CRUD operations example

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(
    title="CRUD Operations Example",
    description="Learning FastAPI - Complete CRUD Operations",
    version="1.0.0"
)

# Models
class BookBase(BaseModel):
    title: str
    author: str
    description: Optional[str] = None
    published_year: int
    pages: int

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    description: Optional[str] = None
    published_year: Optional[int] = None
    pages: Optional[int] = None

class BookResponse(BookBase):
    id: int
    created_at: datetime
    updated_at: datetime

# In-memory database
books_db = [
    {
        "id": 1,
        "title": "The Python Guide",
        "author": "John Smith",
        "description": "Complete guide to Python programming",
        "published_year": 2023,
        "pages": 450,
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    },
    {
        "id": 2,
        "title": "FastAPI Handbook",
        "author": "Jane Doe",
        "description": "Modern web API development with FastAPI",
        "published_year": 2024,
        "pages": 320,
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
]

# Helper function to get next ID
def get_next_id():
    return max([book["id"] for book in books_db], default=0) + 1

# CREATE - Add new book
@app.post("/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate):
    new_book = {
        "id": get_next_id(),
        "title": book.title,
        "author": book.author,
        "description": book.description,
        "published_year": book.published_year,
        "pages": book.pages,
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    books_db.append(new_book)
    return new_book

# READ - Get all books with optional filtering
@app.get("/books", response_model=List[BookResponse])
def get_books(
    skip: int = 0,
    limit: int = 10,
    author: Optional[str] = None,
    year: Optional[int] = None
):
    filtered_books = books_db
    
    # Filter by author if provided
    if author:
        filtered_books = [book for book in filtered_books if author.lower() in book["author"].lower()]
    
    # Filter by year if provided
    if year:
        filtered_books = [book for book in filtered_books if book["published_year"] == year]
    
    # Apply pagination
    return filtered_books[skip:skip + limit]

# READ - Get single book by ID
@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int):
    book = next((book for book in books_db if book["id"] == book_id), None)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {book_id} not found"
        )
    return book

# UPDATE - Update existing book
@app.put("/books/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book_update: BookUpdate):
    book = next((book for book in books_db if book["id"] == book_id), None)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {book_id} not found"
        )
    
    # Update only provided fields
    update_data = book_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        book[field] = value
    
    book["updated_at"] = datetime.now()
    return book

# DELETE - Delete book
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    book_index = next((i for i, book in enumerate(books_db) if book["id"] == book_id), None)
    if book_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {book_id} not found"
        )
    
    deleted_book = books_db.pop(book_index)
    return {
        "message": f"Book '{deleted_book['title']}' deleted successfully",
        "deleted_book_id": book_id
    }

# SEARCH - Search books by title
@app.get("/books/search/{query}", response_model=List[BookResponse])
def search_books(query: str):
    matching_books = [
        book for book in books_db
        if query.lower() in book["title"].lower() or query.lower() in book["description"].lower()
    ]
    return matching_books

# STATISTICS - Get book statistics
@app.get("/books/stats/summary")
def get_book_stats():
    if not books_db:
        return {"message": "No books in database"}
    
    total_books = len(books_db)
    total_pages = sum(book["pages"] for book in books_db)
    avg_pages = total_pages / total_books
    
    authors = list(set(book["author"] for book in books_db))
    years = [book["published_year"] for book in books_db]
    
    return {
        "total_books": total_books,
        "total_pages": total_pages,
        "average_pages": round(avg_pages, 2),
        "unique_authors": len(authors),
        "authors": authors,
        "publication_years": {
            "earliest": min(years),
            "latest": max(years)
        }
    }

# Run with: uvicorn main:app --reload 