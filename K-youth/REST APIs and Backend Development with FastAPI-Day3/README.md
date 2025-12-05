# FastAPI Backend Development Workshop - Day 3

This repository contains hands-on examples for learning FastAPI backend development. Each topic is organized in its own folder with simple, easy-to-understand code examples.

## Workshop Structure

### 1. Basic FastAPI Setup (`01_basic_setup/`)

- Simple FastAPI application
- Running the server
- Basic route handling

### 2. Path Parameters (`02_path_parameters/`)

- Using path parameters
- Type validation
- Multiple parameters

### 3. Query Parameters (`03_query_parameters/`)

- Basic query parameters
- Optional parameters
- Default values

### 4. Request Body (`04_request_body/`)

- POST requests with JSON
- Pydantic models
- Data validation

### 5. Response Models (`05_response_models/`)

- Defining response schemas
- Status codes
- Error handling

### 6. CRUD Operations (`06_crud_operations/`)

- Create, Read, Update, Delete
- In-memory data storage
- RESTful API design

### 7. Database Integration (`07_database/`)

- SQLite database setup
- SQLAlchemy integration
- Database operations

### 8. Authentication (`08_authentication/`)

- JWT tokens
- Login/logout
- Protected routes

### 9. File Upload (`09_file_upload/`)

- Handling file uploads
- File validation
- Storing files

### 10. Middleware & CORS (`10_middleware/`)

- Custom middleware
- CORS configuration
- Request/response processing

## Prerequisites

```bash
pip install fastapi uvicorn python-multipart sqlalchemy python-jose[cryptography] passlib[bcrypt]
```

## Running Examples

Each folder contains a `main.py` file that can be run with:

```bash
uvicorn main:app --reload
```

## API Documentation

FastAPI automatically generates interactive API documentation at:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Learning Path

1. Start with `01_basic_setup/` to understand FastAPI basics
2. Progress through each folder in order
3. Run each example and test the endpoints
4. Modify the code to experiment with different features
5. Check the automatic documentation for each example

Happy Learning! 🚀
