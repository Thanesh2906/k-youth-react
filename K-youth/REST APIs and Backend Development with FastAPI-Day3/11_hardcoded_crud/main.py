from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime
from enum import Enum

app = FastAPI(
    title="Hardcoded CRUD Operations",
    description="FastAPI CRUD operations with hardcoded database values",
    version="1.0.0"
)

# Enums
class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"
    MODERATOR = "moderator"

class UserStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"

# Pydantic Models
class UserBase(BaseModel):
    username: str
    email: str
    full_name: str
    role: UserRole = UserRole.USER
    status: UserStatus = UserStatus.ACTIVE

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    full_name: Optional[str] = None
    role: Optional[UserRole] = None
    status: Optional[UserStatus] = None
    password: Optional[str] = None

class UserResponse(UserBase):
    id: int
    created_at: datetime
    updated_at: datetime
    last_login: Optional[datetime] = None

# Hardcoded Database - In-memory storage
users_database = [
    {
        "id": 1,
        "username": "admin",
        "email": "admin@example.com",
        "full_name": "System Administrator",
        "password": "admin123",
        "role": "admin",
        "status": "active",
        "created_at": datetime(2024, 1, 1, 10, 0, 0),
        "updated_at": datetime(2024, 1, 1, 10, 0, 0),
        "last_login": datetime(2024, 1, 15, 9, 30, 0)
    },
    {
        "id": 2,
        "username": "john_doe",
        "email": "john.doe@example.com",
        "full_name": "John Doe",
        "password": "password123",
        "role": "user",
        "status": "active",
        "created_at": datetime(2024, 1, 5, 14, 30, 0),
        "updated_at": datetime(2024, 1, 10, 16, 45, 0),
        "last_login": datetime(2024, 1, 14, 11, 20, 0)
    },
    {
        "id": 3,
        "username": "jane_smith",
        "email": "jane.smith@example.com",
        "full_name": "Jane Smith",
        "password": "securepass456",
        "role": "moderator",
        "status": "active",
        "created_at": datetime(2024, 1, 8, 9, 15, 0),
        "updated_at": datetime(2024, 1, 12, 13, 20, 0),
        "last_login": datetime(2024, 1, 13, 15, 10, 0)
    },
    {
        "id": 4,
        "username": "bob_wilson",
        "email": "bob.wilson@example.com",
        "full_name": "Bob Wilson",
        "password": "mypassword789",
        "role": "user",
        "status": "inactive",
        "created_at": datetime(2024, 1, 3, 11, 45, 0),
        "updated_at": datetime(2024, 1, 11, 10, 30, 0),
        "last_login": datetime(2024, 1, 11, 8, 45, 0)
    },
    {
        "id": 5,
        "username": "alice_brown",
        "email": "alice.brown@example.com",
        "full_name": "Alice Brown",
        "password": "alicepass321",
        "role": "user",
        "status": "suspended",
        "created_at": datetime(2024, 1, 7, 16, 20, 0),
        "updated_at": datetime(2024, 1, 9, 12, 15, 0),
        "last_login": datetime(2024, 1, 9, 14, 30, 0)
    }
]

# Helper Functions
def get_next_id():
    """Generate next available ID"""
    return max([user["id"] for user in users_database], default=0) + 1

def find_user_by_id(user_id: int):
    """Find user by ID"""
    return next((user for user in users_database if user["id"] == user_id), None)

def find_user_by_username(username: str):
    """Find user by username"""
    return next((user for user in users_database if user["username"] == username), None)

def find_user_by_email(email: str):
    """Find user by email"""
    return next((user for user in users_database if user["email"] == email), None)

# Root endpoint
@app.get("/")
def root():
    return {
        "message": "Welcome to Hardcoded CRUD API",
        "total_users": len(users_database),
        "endpoints": {
            "create_user": "POST /users",
            "get_all_users": "GET /users",
            "get_user": "GET /users/{user_id}",
            "update_user": "PUT /users/{user_id}",
            "delete_user": "DELETE /users/{user_id}",
            "search_users": "GET /users/search/{query}",
            "get_stats": "GET /users/stats"
        }
    }

# CREATE - Add new user
@app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    # Check if username already exists
    if find_user_by_username(user.username):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Username '{user.username}' already exists"
        )
    
    # Check if email already exists
    if find_user_by_email(user.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Email '{user.email}' already exists"
        )
    
    # Create new user
    new_user = {
        "id": get_next_id(),
        "username": user.username,
        "email": user.email,
        "full_name": user.full_name,
        "password": user.password,
        "role": user.role,
        "status": user.status,
        "created_at": datetime.now(),
        "updated_at": datetime.now(),
        "last_login": None
    }
    
    users_database.append(new_user)
    return new_user

# READ - Get all users with filtering and pagination
@app.get("/users", response_model=List[UserResponse])
def get_users(
    skip: int = 0,
    limit: int = 10,
    role: Optional[UserRole] = None,
    status: Optional[UserStatus] = None,
    search: Optional[str] = None
):
    filtered_users = users_database
    
    # Filter by role
    if role:
        filtered_users = [user for user in filtered_users if user["role"] == role]
    
    # Filter by status
    if status:
        filtered_users = [user for user in filtered_users if user["status"] == status]
    
    # Search in username, email, or full_name
    if search:
        search_lower = search.lower()
        filtered_users = [
            user for user in filtered_users
            if (search_lower in user["username"].lower() or
                search_lower in user["email"].lower() or
                search_lower in user["full_name"].lower())
        ]
    
    # Apply pagination
    return filtered_users[skip:skip + limit]

# READ - Get single user by ID
@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    user = find_user_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return user

# UPDATE - Update existing user
@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_update: UserUpdate):
    user = find_user_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    # Get update data
    update_data = user_update.dict(exclude_unset=True)
    
    # Check for username conflicts (if username is being updated)
    if "username" in update_data:
        existing_user = find_user_by_username(update_data["username"])
        if existing_user and existing_user["id"] != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Username '{update_data['username']}' already exists"
            )
    
    # Check for email conflicts (if email is being updated)
    if "email" in update_data:
        existing_user = find_user_by_email(update_data["email"])
        if existing_user and existing_user["id"] != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Email '{update_data['email']}' already exists"
            )
    
    # Update user fields
    for field, value in update_data.items():
        user[field] = value
    
    user["updated_at"] = datetime.now()
    return user

# DELETE - Delete user
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    user_index = next((i for i, user in enumerate(users_database) if user["id"] == user_id), None)
    if user_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    deleted_user = users_database.pop(user_index)
    return {
        "message": f"User '{deleted_user['username']}' deleted successfully",
        "deleted_user_id": user_id,
        "deleted_user_info": {
            "username": deleted_user["username"],
            "email": deleted_user["email"],
            "full_name": deleted_user["full_name"]
        }
    }

# SEARCH - Search users by query
@app.get("/users/search/{query}", response_model=List[UserResponse])
def search_users(query: str):
    query_lower = query.lower()
    matching_users = [
        user for user in users_database
        if (query_lower in user["username"].lower() or
            query_lower in user["email"].lower() or
            query_lower in user["full_name"].lower())
    ]
    return matching_users

# STATISTICS - Get user statistics
@app.get("/users/stats")
def get_user_stats():
    if not users_database:
        return {"message": "No users in database"}
    
    total_users = len(users_database)
    
    # Count by role
    role_counts = {}
    for role in UserRole:
        role_counts[role.value] = len([user for user in users_database if user["role"] == role])
    
    # Count by status
    status_counts = {}
    for status in UserStatus:
        status_counts[status.value] = len([user for user in users_database if user["status"] == status])
    
    # Recent activity
    recent_users = sorted(users_database, key=lambda x: x["created_at"], reverse=True)[:3]
    last_logins = [user for user in users_database if user["last_login"]]
    last_logins.sort(key=lambda x: x["last_login"], reverse=True)
    
    return {
        "total_users": total_users,
        "role_distribution": role_counts,
        "status_distribution": status_counts,
        "recent_users": [
            {
                "id": user["id"],
                "username": user["username"],
                "created_at": user["created_at"]
            }
            for user in recent_users
        ],
        "recent_logins": [
            {
                "id": user["id"],
                "username": user["username"],
                "last_login": user["last_login"]
            }
            for user in last_logins[:3]
        ]
    }

# UTILITY - Get users by role
@app.get("/users/role/{role}", response_model=List[UserResponse])
def get_users_by_role(role: UserRole):
    users_with_role = [user for user in users_database if user["role"] == role]
    return users_with_role

# UTILITY - Get users by status
@app.get("/users/status/{status}", response_model=List[UserResponse])
def get_users_by_status(status: UserStatus):
    users_with_status = [user for user in users_database if user["status"] == status]
    return users_with_status

# UTILITY - Update user status
@app.patch("/users/{user_id}/status")
def update_user_status(user_id: int, new_status: UserStatus):
    user = find_user_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    old_status = user["status"]
    user["status"] = new_status
    user["updated_at"] = datetime.now()
    
    return {
        "message": f"User status updated successfully",
        "user_id": user_id,
        "username": user["username"],
        "old_status": old_status,
        "new_status": new_status
    }

# Run with: uvicorn main:app --reload 