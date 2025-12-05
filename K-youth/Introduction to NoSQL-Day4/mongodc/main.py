from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import uvicorn
from mongodc.config import get_settings, validate_config, is_debug
from mongodc.services.database import connect_to_mongo, close_mongo_connection
from mongodc.routers.users import router as user_router

# Application lifespan manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle application startup and shutdown"""
    # Startup
    print("Starting MongoDB CRUD API...")
    
    # Validate configuration
    try:
        validate_config()
        print("✓ Configuration validated")
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        raise
    
    # Connect to MongoDB
    try:
        await connect_to_mongo()
        print("✓ Connected to MongoDB")
    except Exception as e:
        print(f"❌ Failed to connect to MongoDB: {e}")
        raise
    
    print("🚀 Application started successfully!")
    
    yield
    
    # Shutdown
    print("Shutting down MongoDB CRUD API...")
    await close_mongo_connection()
    print("👋 Application shutdown complete!")

# Get settings
settings = get_settings()

# Create FastAPI application
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description=settings.api_description,
    debug=is_debug(),
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(user_router, prefix="/api/v1")

# Health check endpoint
@app.get("/")
async def root():
    """Root endpoint - API health check"""
    return {
        "message": "MongoDB CRUD API is running!",
        "version": settings.api_version,
        "environment": settings.environment,
        "docs_url": "/docs"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        # You can add database connection check here
        return {
            "status": "healthy",
            "version": settings.api_version,
            "environment": settings.environment
        }
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Service unavailable: {str(e)}")

# Exception handlers
@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    """Handle ValueError exceptions"""
    return HTTPException(status_code=400, detail=str(exc))

@app.exception_handler(404)
async def not_found_handler(request, exc):
    """Handle 404 errors"""
    return HTTPException(status_code=404, detail="Resource not found")

# Main function to run the application
def main():
    """Run the application"""
    uvicorn.run(
        "mongodc.main:app",
        host=settings.host,
        port=settings.port,
        reload=is_debug(),
        log_level="debug" if is_debug() else "info"
    )

if __name__ == "__main__":
    main() 