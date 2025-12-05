# 05_response_models/main.py
# Learning response models and status codes in FastAPI

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

app = FastAPI(
    title="Response Models Example",
    description="Learning FastAPI - Response Models and Status Codes",
    version="1.0.0"
)

# Response models
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    created_at: datetime
    is_active: bool

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool

class ErrorResponse(BaseModel):
    error: str
    message: str
    status_code: int

class SuccessResponse(BaseModel):
    message: str
    data: Optional[dict] = None

# Input models
class UserCreate(BaseModel):
    name: str
    email: str

class ProductCreate(BaseModel):
    name: str
    price: float

# Fake database
users_db = [
    {"id": 1, "name": "John Doe", "email": "john@example.com", "created_at": datetime.now(), "is_active": True},
    {"id": 2, "name": "Jane Smith", "email": "jane@example.com", "created_at": datetime.now(), "is_active": False}
]

products_db = [
    {"id": 1, "name": "Laptop", "price": 999.99, "in_stock": True},
    {"id": 2, "name": "Mouse", "price": 29.99, "in_stock": False}
]

# GET with response model
@app.get("/users", response_model=List[UserResponse])
def get_users():
    return users_db

# GET single item with response model
@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return user

# POST with response model and status code
@app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    new_user = {
        "id": len(users_db) + 1,
        "name": user.name,
        "email": user.email,
        "created_at": datetime.now(),
        "is_active": True
    }
    users_db.append(new_user)
    return new_user

# PUT with response model
@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserCreate):
    existing_user = next((u for u in users_db if u["id"] == user_id), None)
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    existing_user["name"] = user.name
    existing_user["email"] = user.email
    return existing_user

# DELETE with custom response
@app.delete("/users/{user_id}", response_model=SuccessResponse)
def delete_user(user_id: int):
    user_index = next((i for i, u in enumerate(users_db) if u["id"] == user_id), None)
    if user_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    deleted_user = users_db.pop(user_index)
    return SuccessResponse(
        message=f"User {deleted_user['name']} deleted successfully",
        data={"deleted_user_id": user_id}
    )

# Multiple response models based on status code
@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = next((p for p in products_db if p["id"] == product_id), None)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found"
        )
    return product

# Custom error handling
@app.get("/users/{user_id}/activate")
def activate_user(user_id: int):
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    if user["is_active"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User is already active"
        )
    
    user["is_active"] = True
    return SuccessResponse(
        message=f"User {user['name']} activated successfully"
    )

# Run with: uvicorn main:app --reload 