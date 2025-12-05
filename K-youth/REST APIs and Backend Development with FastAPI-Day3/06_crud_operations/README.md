# CRUD Operations

This example demonstrates complete CRUD (Create, Read, Update, Delete) operations using FastAPI.

## What you'll learn:

- Complete CRUD operations
- RESTful API design
- Data filtering and pagination
- Search functionality
- Statistics endpoints

## How to run:

```bash
cd 06_crud_operations
uvicorn main:app --reload
```

## API Endpoints:

### CREATE

```bash
POST /books
{
  "title": "Learning FastAPI",
  "author": "Tech Author",
  "description": "Comprehensive FastAPI guide",
  "published_year": 2024,
  "pages": 500
}
```

### READ

- `GET /books` - Get all books (with pagination)
- `GET /books?skip=0&limit=5` - Paginated results
- `GET /books?author=John` - Filter by author
- `GET /books?year=2023` - Filter by year
- `GET /books/1` - Get specific book

### UPDATE

```bash
PUT /books/1
{
  "title": "Updated Title",
  "author": "Updated Author",
  "description": "Updated description",
  "published_year": 2024,
  "pages": 600
}
```

### DELETE

`DELETE /books/1` - Delete book with ID 1

### SEARCH

`GET /books/search/python` - Search books containing "python"

### STATISTICS

`GET /books/stats/summary` - Get database statistics

## Try these examples:

1. Create a few books
2. Search for books by title
3. Filter books by author
4. Update a book's information
5. Delete a book
6. Check statistics
