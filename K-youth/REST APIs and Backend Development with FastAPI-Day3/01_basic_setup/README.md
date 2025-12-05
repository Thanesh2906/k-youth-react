# Basic FastAPI Setup

This example shows the simplest FastAPI application setup.

## What you'll learn:

- How to create a FastAPI instance
- Basic route definitions
- HTTP GET methods
- JSON responses

## How to run:

```bash
cd 01_basic_setup
uvicorn main:app --reload
```

## Test the endpoints:

- `GET /` - Root endpoint
- `GET /hello` - Simple greeting
- `GET /health` - Health check

## Try it:

1. Run the server
2. Visit http://localhost:8000/docs
3. Test each endpoint using the interactive documentation
