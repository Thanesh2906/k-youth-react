# Request Body

This example demonstrates how to handle request bodies using Pydantic models in FastAPI.

## What you'll learn:

- Pydantic models for data validation
- POST and PUT requests
- Optional fields and default values
- Custom validators
- Nested models
- Mixing path, query, and body parameters

## How to run:

```bash
cd 04_request_body
uvicorn main:app --reload
```

## Test the endpoints:

### Create User

```bash
POST /users
{
  "name": "John Doe",
  "email": "john@example.com",
  "age": 25
}
```

### Create Product

```bash
POST /products
{
  "name": "Laptop",
  "description": "Gaming laptop",
  "price": 999.99,
  "in_stock": true
}
```

### Register User (with validation)

```bash
POST /register
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "securepassword",
  "age": 25
}
```

### Create User with Address (nested model)

```bash
POST /users-with-address
{
  "name": "John Doe",
  "email": "john@example.com",
  "address": {
    "street": "123 Main St",
    "city": "New York",
    "country": "USA",
    "postal_code": "10001"
  }
}
```

## Try validation errors:

- Try age < 18 in registration
- Try password < 6 characters
- Try missing required fields
