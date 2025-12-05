#!/usr/bin/env python3
"""
FastAPI with MongoDB Integration
Main application file demonstrating modern web API with MongoDB
"""

from fastapi import FastAPI, HTTPException, Depends, Query, status
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import uvicorn
from contextlib import asynccontextmanager

from database import connect_to_mongo, close_mongo_connection, get_database
from models import Student, StudentCreate, StudentUpdate, StudentResponse
from crud import StudentCRUD

# Lifespan context manager for startup/shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle application startup and shutdown"""
    # Startup
    await connect_to_mongo()
    yield
    # Shutdown
    await close_mongo_connection()

# Create FastAPI application
app = FastAPI(
    title="Student Management API",
    description="A modern REST API for student management using FastAPI and MongoDB",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize CRUD operations
student_crud = StudentCRUD()

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Welcome to Student Management API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        db = await get_database()
        # Simple ping to check database connection
        await db.command("ping")
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Database connection failed: {str(e)}"
        )

# Student endpoints
@app.post("/students/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
async def create_student(student: StudentCreate):
    """Create a new student"""
    try:
        created_student = await student_crud.create_student(student)
        return created_student
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create student: {str(e)}"
        )

@app.get("/students/", response_model=List[StudentResponse])
async def get_students(
    skip: int = Query(0, ge=0, description="Number of students to skip"),
    limit: int = Query(10, ge=1, le=100, description="Number of students to return"),
    search: Optional[str] = Query(None, description="Search by name or email"),
    major: Optional[str] = Query(None, description="Filter by major"),
    min_gpa: Optional[float] = Query(None, ge=0.0, le=4.0, description="Minimum GPA"),
    max_gpa: Optional[float] = Query(None, ge=0.0, le=4.0, description="Maximum GPA")
):
    """Get all students with optional filtering and pagination"""
    try:
        students = await student_crud.get_students(
            skip=skip, 
            limit=limit,
            search=search,
            major=major,
            min_gpa=min_gpa,
            max_gpa=max_gpa
        )
        return students
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve students: {str(e)}"
        )

@app.get("/students/{student_id}", response_model=StudentResponse)
async def get_student(student_id: str):
    """Get a specific student by ID"""
    try:
        student = await student_crud.get_student_by_id(student_id)
        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Student with ID {student_id} not found"
            )
        return student
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve student: {str(e)}"
        )

@app.put("/students/{student_id}", response_model=StudentResponse)
async def update_student(student_id: str, student_update: StudentUpdate):
    """Update a specific student"""
    try:
        updated_student = await student_crud.update_student(student_id, student_update)
        if not updated_student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Student with ID {student_id} not found"
            )
        return updated_student
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update student: {str(e)}"
        )

@app.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(student_id: str):
    """Delete a specific student"""
    try:
        deleted = await student_crud.delete_student(student_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Student with ID {student_id} not found"
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete student: {str(e)}"
        )

# Statistics endpoints
@app.get("/students/stats/summary")
async def get_student_statistics():
    """Get student statistics summary"""
    try:
        stats = await student_crud.get_student_statistics()
        return stats
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve statistics: {str(e)}"
        )

@app.get("/students/stats/majors")
async def get_majors_distribution():
    """Get distribution of students by major"""
    try:
        distribution = await student_crud.get_majors_distribution()
        return distribution
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve majors distribution: {str(e)}"
        )

# Bulk operations
@app.post("/students/bulk", response_model=List[StudentResponse])
async def create_students_bulk(students: List[StudentCreate]):
    """Create multiple students at once"""
    try:
        created_students = await student_crud.create_students_bulk(students)
        return created_students
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create students: {str(e)}"
        )

@app.delete("/students/bulk")
async def delete_students_bulk(student_ids: List[str]):
    """Delete multiple students at once"""
    try:
        deleted_count = await student_crud.delete_students_bulk(student_ids)
        return {"deleted_count": deleted_count}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete students: {str(e)}"
        )

# Error handler for validation errors
@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    return HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=str(exc)
    )

if __name__ == "__main__":
    # Run the application
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 