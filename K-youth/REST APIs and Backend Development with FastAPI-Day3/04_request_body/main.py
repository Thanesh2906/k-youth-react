# 04_request_body/main.py
# Learning request body with Pydantic models in FastAPI

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime

app = FastAPI(
    title="Request Body Example",
    description="Learning FastAPI - Request Body with Pydantic",
    version="1.0.0"
)

# Simple Pydantic model
class User(BaseModel):
    name: str
    email: str
    age: int

# Model with optional fields
class Product(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    in_stock: bool = True

# Model with validation
class UserRegistration(BaseModel):
    username: str
    email: str
    password: str
    age: int
    
    @validator('age')
    def validate_age(cls, v):
        if v < 18:
            raise ValueError('Age must be 18 or older')
        return v
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 6:
            raise ValueError('Password must be at least 6 characters')
        return v

# Nested model
class Address(BaseModel):
    street: str
    city: str
    country: str
    postal_code: str

class UserWithAddress(BaseModel):
    name: str
    email: str
    address: Address

# Simple POST request
@app.post("/users")
def create_user(user: User):
    return {
        "message": "User created successfully",
        "user": user,
        "created_at": datetime.now()
    }

# POST with optional fields
@app.post("/products")
def create_product(product: Product):
    return {
        "message": "Product created successfully",
        "product": product,
        "id": 123  # Simulated ID
    }

# POST with validation
@app.post("/register")
def register_user(user: UserRegistration):
    return {
        "message": "User registered successfully",
        "username": user.username,
        "email": user.email
        # Note: Never return password in response
    }

# POST with nested model
@app.post("/users-with-address")
def create_user_with_address(user: UserWithAddress):
    return {
        "message": "User with address created successfully",
        "user": user
    }

# PUT request for updates
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    return {
        "message": f"User {user_id} updated successfully",
        "user_id": user_id,
        "updated_data": user
    }

# Mixed path, query, and body parameters
@app.post("/users/{user_id}/products")
def create_user_product(
    user_id: int,
    product: Product,
    notify: bool = True
):
    return {
        "message": "Product created for user",
        "user_id": user_id,
        "product": product,
        "notification_sent": notify
    }

# Run with: uvicorn main:app --reload 