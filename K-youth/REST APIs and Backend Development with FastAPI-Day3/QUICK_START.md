# FastAPI Workshop - Quick Start Guide

## Prerequisites

Make sure you have Python 3.7+ installed on your system.

## Installation

1. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Examples

Each example is in its own folder. To run any example:

```bash
cd <folder_name>
uvicorn main:app --reload
```

For example:

```bash
cd 01_basic_setup
uvicorn main:app --reload
```

## Access Documentation

Once running, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Learning Path

Follow this order for the best learning experience:

1. **01_basic_setup** - Start here to understand FastAPI basics
2. **02_path_parameters** - Learn about URL parameters
3. **03_query_parameters** - Understand query strings
4. **04_request_body** - Handle POST requests with JSON
5. **05_response_models** - Structure your API responses
6. **06_crud_operations** - Build a complete REST API
7. **07_database** - Add database persistence
8. **08_authentication** - Secure your API
9. **09_file_upload** - Handle file uploads
10. **10_middleware** - Add middleware and CORS

## Testing APIs

You can test the APIs using:

- **Swagger UI** (built-in): http://localhost:8000/docs
- **curl** commands (examples in each README)
- **Postman** or similar tools

## Common Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run with auto-reload
uvicorn main:app --reload

# Run on different port
uvicorn main:app --reload --port 8080

# Run with host binding
uvicorn main:app --reload --host 0.0.0.0
```

## Troubleshooting

- If you get import errors, make sure all dependencies are installed
- If port 8000 is busy, use `--port 8080` or another port
- Check the console for error messages and logs
- Each folder has its own README with specific instructions

## Next Steps

After completing all examples:

1. Try modifying the code to add new features
2. Combine concepts from different examples
3. Build your own API project
4. Explore FastAPI documentation for advanced features

Happy coding! 🚀
