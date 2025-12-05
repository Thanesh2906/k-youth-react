# Path Parameters

This example demonstrates how to use path parameters in FastAPI.

## What you'll learn:

- Path parameters with type validation
- Multiple path parameters
- String, integer, and boolean parameters
- Basic validation

## How to run:

```bash
cd 02_path_parameters
uvicorn main:app --reload
```

## Test the endpoints:

- `GET /users/123` - Get user with ID 123
- `GET /items/laptop` - Get item named "laptop"
- `GET /users/1/items/5` - Get item 5 for user 1
- `GET /categories/electronics` - Get electronics category
- `GET /products/10/active/true` - Get active status for product 10

## Try different inputs:

- Try `/users/abc` - Should return validation error
- Try `/categories/invalid` - Should return custom error message
- Try `/products/1/active/false` - Boolean parameter example
