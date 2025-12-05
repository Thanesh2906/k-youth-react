#!/usr/bin/env python3
"""
Pydantic Models
Data validation models for FastAPI application
"""

from pydantic import BaseModel, Field, EmailStr, validator
from typing import List, Optional, Dict, Any
from datetime import datetime
from bson import ObjectId

class PyObjectId(ObjectId):
    """Custom ObjectId type for Pydantic"""
    
    @classmethod
    def __get_validators__(cls):
        yield cls.validate
    
    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)
    
    @classmethod
    def __modify_schema__(cls, field_schema):
        field_schema.update(type="string")

class Address(BaseModel):
    """Address model"""
    street: str = Field(..., min_length=1, max_length=200)
    city: str = Field(..., min_length=1, max_length=100)
    state: str = Field(..., min_length=2, max_length=50)
    zip_code: str = Field(..., min_length=5, max_length=10, alias="zip")
    country: str = Field(default="USA", max_length=50)
    
    class Config:
        allow_population_by_field_name = True
        schema_extra = {
            "example": {
                "street": "123 Main St",
                "city": "Boston",
                "state": "MA",
                "zip": "02101",
                "country": "USA"
            }
        }

class StudentBase(BaseModel):
    """Base student model with common fields"""
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    age: int = Field(..., ge=16, le=100)
    major: str = Field(..., min_length=1, max_length=100)
    gpa: float = Field(..., ge=0.0, le=4.0)
    courses: List[str] = Field(default_factory=list)
    address: Optional[Address] = None
    phone: Optional[str] = Field(None, regex=r'^\+?1?\d{9,15}$')
    
    @validator('courses')
    def validate_courses(cls, v):
        if len(v) > 10:
            raise ValueError('Maximum 10 courses allowed')
        return v
    
    @validator('name')
    def validate_name(cls, v):
        if not v.strip():
            raise ValueError('Name cannot be empty')
        return v.strip().title()
    
    @validator('major')
    def validate_major(cls, v):
        return v.strip().title()

class StudentCreate(StudentBase):
    """Model for creating a new student"""
    student_id: str = Field(..., min_length=1, max_length=20)
    enrollment_date: Optional[datetime] = Field(default_factory=datetime.now)
    active: bool = Field(default=True)
    
    @validator('student_id')
    def validate_student_id(cls, v):
        if not v.strip():
            raise ValueError('Student ID cannot be empty')
        return v.strip().upper()
    
    class Config:
        schema_extra = {
            "example": {
                "student_id": "S001",
                "name": "John Doe",
                "email": "john.doe@university.edu",
                "age": 20,
                "major": "Computer Science",
                "gpa": 3.8,
                "courses": ["Python Programming", "Database Systems"],
                "address": {
                    "street": "123 Main St",
                    "city": "Boston",
                    "state": "MA",
                    "zip": "02101",
                    "country": "USA"
                },
                "phone": "+1234567890",
                "active": True
            }
        }

class StudentUpdate(BaseModel):
    """Model for updating a student"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, ge=16, le=100)
    major: Optional[str] = Field(None, min_length=1, max_length=100)
    gpa: Optional[float] = Field(None, ge=0.0, le=4.0)
    courses: Optional[List[str]] = None
    address: Optional[Address] = None
    phone: Optional[str] = Field(None, regex=r'^\+?1?\d{9,15}$')
    active: Optional[bool] = None
    
    @validator('courses')
    def validate_courses(cls, v):
        if v is not None and len(v) > 10:
            raise ValueError('Maximum 10 courses allowed')
        return v
    
    @validator('name')
    def validate_name(cls, v):
        if v is not None:
            if not v.strip():
                raise ValueError('Name cannot be empty')
            return v.strip().title()
        return v
    
    @validator('major')
    def validate_major(cls, v):
        if v is not None:
            return v.strip().title()
        return v
    
    class Config:
        schema_extra = {
            "example": {
                "name": "Jane Doe",
                "email": "jane.doe@university.edu",
                "gpa": 3.9,
                "courses": ["Advanced Python", "Machine Learning"],
                "active": True
            }
        }

class StudentResponse(StudentBase):
    """Model for student response"""
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    student_id: str
    enrollment_date: datetime
    active: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}
        schema_extra = {
            "example": {
                "id": "507f1f77bcf86cd799439011",
                "student_id": "S001",
                "name": "John Doe",
                "email": "john.doe@university.edu",
                "age": 20,
                "major": "Computer Science",
                "gpa": 3.8,
                "courses": ["Python Programming", "Database Systems"],
                "address": {
                    "street": "123 Main St",
                    "city": "Boston",
                    "state": "MA",
                    "zip": "02101",
                    "country": "USA"
                },
                "phone": "+1234567890",
                "enrollment_date": "2023-09-01T00:00:00",
                "active": True,
                "created_at": "2023-09-01T10:00:00",
                "updated_at": "2023-09-01T10:00:00"
            }
        }

class Student(StudentResponse):
    """Complete student model"""
    pass

# Additional models for API responses
class StudentStats(BaseModel):
    """Student statistics model"""
    total_students: int
    active_students: int
    inactive_students: int
    average_gpa: float
    average_age: float
    most_popular_major: str
    
    class Config:
        schema_extra = {
            "example": {
                "total_students": 150,
                "active_students": 145,
                "inactive_students": 5,
                "average_gpa": 3.2,
                "average_age": 21.5,
                "most_popular_major": "Computer Science"
            }
        }

class MajorDistribution(BaseModel):
    """Major distribution model"""
    major: str
    count: int
    percentage: float
    
    class Config:
        schema_extra = {
            "example": {
                "major": "Computer Science",
                "count": 45,
                "percentage": 30.0
            }
        }

class ErrorResponse(BaseModel):
    """Error response model"""
    detail: str
    status_code: int
    timestamp: datetime = Field(default_factory=datetime.now)
    
    class Config:
        schema_extra = {
            "example": {
                "detail": "Student not found",
                "status_code": 404,
                "timestamp": "2023-09-01T10:00:00"
            }
        }

class BulkOperationResponse(BaseModel):
    """Bulk operation response model"""
    success_count: int
    failed_count: int
    errors: List[str] = Field(default_factory=list)
    
    class Config:
        schema_extra = {
            "example": {
                "success_count": 8,
                "failed_count": 2,
                "errors": ["Invalid email format", "Student ID already exists"]
            }
        } 