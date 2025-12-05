# 10_middleware/main.py
# Middleware and CORS configuration

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
import time
import logging
from typing import Callable

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Middleware & CORS Example",
    description="Learning FastAPI - Middleware and CORS Configuration",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8080"],  # React, Vue dev servers
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# Trusted Host Middleware (security)
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["localhost", "127.0.0.1", "*.example.com"]
)

# Custom middleware for request timing
@app.middleware("http")
async def add_process_time_header(request: Request, call_next: Callable) -> Response:
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response

# Custom middleware for logging
@app.middleware("http")
async def log_requests(request: Request, call_next: Callable) -> Response:
    # Log request
    logger.info(f"Request: {request.method} {request.url}")
    logger.info(f"Headers: {dict(request.headers)}")
    
    # Process request
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    
    # Log response
    logger.info(f"Response: {response.status_code} - {process_time:.4f}s")
    
    return response

# Custom middleware for request counting
request_count = {"total": 0, "by_method": {}}

@app.middleware("http")
async def count_requests(request: Request, call_next: Callable) -> Response:
    # Increment counters
    request_count["total"] += 1
    method = request.method
    request_count["by_method"][method] = request_count["by_method"].get(method, 0) + 1
    
    response = await call_next(request)
    return response

# Custom middleware for API key validation (simple example)
@app.middleware("http")
async def validate_api_key(request: Request, call_next: Callable) -> Response:
    # Skip validation for documentation and some endpoints
    if request.url.path in ["/docs", "/openapi.json", "/", "/health", "/stats"]:
        return await call_next(request)
    
    # Check for API key in header
    api_key = request.headers.get("X-API-Key")
    if not api_key:
        return JSONResponse(
            status_code=401,
            content={"error": "API key required", "message": "Please provide X-API-Key header"}
        )
    
    # Simple validation (in production, use proper validation)
    if api_key != "my-secret-api-key":
        return JSONResponse(
            status_code=403,
            content={"error": "Invalid API key", "message": "The provided API key is invalid"}
        )
    
    return await call_next(request)

# Routes
@app.get("/")
def read_root():
    return {"message": "Welcome to Middleware & CORS Example"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "middleware": "working"}

@app.get("/stats")
def get_request_stats():
    return {
        "total_requests": request_count["total"],
        "requests_by_method": request_count["by_method"]
    }

@app.get("/protected")
def protected_route():
    return {"message": "This route requires API key", "data": "secret information"}

@app.post("/data")
def create_data(data: dict):
    return {"message": "Data created", "received": data}

@app.get("/slow")
async def slow_endpoint():
    # Simulate slow processing
    await asyncio.sleep(2)
    return {"message": "This was a slow endpoint"}

# Error handling middleware
@app.middleware("http")
async def catch_exceptions(request: Request, call_next: Callable) -> Response:
    try:
        return await call_next(request)
    except Exception as e:
        logger.error(f"Unhandled exception: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"error": "Internal server error", "message": "Something went wrong"}
        )

# CORS test endpoint
@app.get("/cors-test")
def cors_test():
    return {
        "message": "CORS test successful",
        "note": "This endpoint can be called from allowed origins"
    }

# Custom headers middleware
@app.middleware("http")
async def add_custom_headers(request: Request, call_next: Callable) -> Response:
    response = await call_next(request)
    response.headers["X-Custom-Header"] = "FastAPI-Workshop"
    response.headers["X-API-Version"] = "1.0.0"
    return response

# Rate limiting middleware (simple example)
from collections import defaultdict
from datetime import datetime, timedelta

rate_limit_storage = defaultdict(list)

@app.middleware("http")
async def rate_limit(request: Request, call_next: Callable) -> Response:
    # Skip rate limiting for documentation
    if request.url.path in ["/docs", "/openapi.json", "/"]:
        return await call_next(request)
    
    # Get client IP
    client_ip = request.client.host
    current_time = datetime.now()
    
    # Clean old requests (older than 1 minute)
    rate_limit_storage[client_ip] = [
        req_time for req_time in rate_limit_storage[client_ip]
        if current_time - req_time < timedelta(minutes=1)
    ]
    
    # Check rate limit (10 requests per minute)
    if len(rate_limit_storage[client_ip]) >= 10:
        return JSONResponse(
            status_code=429,
            content={"error": "Rate limit exceeded", "message": "Too many requests. Try again later."}
        )
    
    # Add current request
    rate_limit_storage[client_ip].append(current_time)
    
    return await call_next(request)

# Import asyncio for slow endpoint
import asyncio

# Run with: uvicorn main:app --reload 