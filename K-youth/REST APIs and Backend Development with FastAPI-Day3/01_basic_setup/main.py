# 01_basic_setup/main.py
# This is the simplest FastAPI application

from fastapi import FastAPI

# Create FastAPI instance
app = FastAPI(
    title="Basic FastAPI Setup",
    description="Learning FastAPI - Basic Setup Example",
    version="1.0.0"
)

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

# Simple greeting endpoint
@app.get("/hello")
def say_hello():
    return {"greeting": "Hello from FastAPI!"}

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "FastAPI Basic Setup"}

# Run with: uvicorn main:app --reload
# Visit: http://localhost:8000/docs for automatic documentation 