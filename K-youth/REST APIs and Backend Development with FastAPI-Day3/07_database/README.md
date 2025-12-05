# Database Integration

This example demonstrates how to integrate SQLAlchemy with FastAPI for database operations.

## What you'll learn:

- SQLAlchemy ORM setup
- Database models and tables
- Dependency injection for database sessions
- CRUD operations with database
- Database queries and filtering

## How to run:

```bash
cd 07_database
uvicorn main:app --reload
```

## Features:

- SQLite database (books.db will be created automatically)
- Automatic table creation
- Database session management
- ORM-based CRUD operations

## Test the endpoints:

### Create a book

```bash
POST /books
{
  "title": "Database Guide",
  "author": "DB Expert",
  "description": "Complete database guide",
  "price": 49.99,
  "in_stock": true
}
```

### Get all books

`GET /books?skip=0&limit=10`

### Get book by ID

`GET /books/1`

### Update book

```bash
PUT /books/1
{
  "title": "Updated Database Guide",
  "price": 59.99
}
```

### Delete book

`DELETE /books/1`

### Search books

`GET /books/search/database`

### Get books by author

`GET /books/author/Expert`

### Get statistics

`GET /books/stats/summary`

## Database file:

The SQLite database file `books.db` will be created in the same directory when you first run the application.
