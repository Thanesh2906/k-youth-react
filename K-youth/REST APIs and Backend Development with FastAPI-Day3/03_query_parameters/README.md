# Query Parameters

This example demonstrates how to use query parameters in FastAPI.

## What you'll learn:

- Required query parameters
- Optional query parameters
- Default values
- Multiple query parameters
- Mixing path and query parameters

## How to run:

```bash
cd 03_query_parameters
uvicorn main:app --reload
```

## Test the endpoints:

- `GET /search?q=laptop` - Search with required parameter
- `GET /users` - Get all users (no query params)
- `GET /users?active=true` - Get active users only
- `GET /items?skip=5&limit=20` - Pagination example
- `GET /products?category=electronics&min_price=100&max_price=500` - Multiple filters
- `GET /tags?tags=tech,gadgets,mobile` - List parameter example
- `GET /users/123/posts?published=false&limit=3` - Mixed parameters

## Try different combinations:

- Test with and without optional parameters
- Try different data types (bool, int, float, string)
- Experiment with default values
