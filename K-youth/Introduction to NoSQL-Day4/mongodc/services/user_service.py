from bson import ObjectId
from typing import Optional, List
from datetime import datetime
from mongodc.models.user import UserCreate, UserUpdate, UserResponse
from mongodc.services.database import get_user_collection
from mongodc.utils.password import hash_password

async def create_user(user: UserCreate) -> str:
    """Create a new user"""
    collection = get_user_collection()
    
    # Check if user with email already exists
    existing_user = await collection.find_one({"email": user.email})
    if existing_user:
        raise ValueError("User with this email already exists")
    
    # Hash the password
    hashed_password = hash_password(user.password)
    
    # Create user document
    user_doc = {
        "name": user.name,
        "email": user.email,
        "age": user.age,
        "active": user.active,
        "password": hashed_password,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    # Insert user
    result = await collection.insert_one(user_doc)
    return str(result.inserted_id)

async def get_user_by_id(user_id: str) -> Optional[UserResponse]:
    """Get a user by ID"""
    collection = get_user_collection()
    user = await collection.find_one({"_id": ObjectId(user_id)})
    
    if user:
        return UserResponse(**user)
    return None

async def get_all_users(skip: int = 0, limit: int = 100) -> List[UserResponse]:
    """Get all users with pagination"""
    collection = get_user_collection()
    cursor = collection.find({}).skip(skip).limit(limit)
    users = []
    
    async for user in cursor:
        users.append(UserResponse(**user))
    
    return users

async def update_user(user_id: str, user_update: UserUpdate) -> Optional[UserResponse]:
    """Update a user"""
    collection = get_user_collection()
    
    # Build update document
    update_doc = {}
    if user_update.name is not None:
        update_doc["name"] = user_update.name
    if user_update.email is not None:
        # Check if email is already taken by another user
        existing_user = await collection.find_one({
            "email": user_update.email,
            "_id": {"$ne": ObjectId(user_id)}
        })
        if existing_user:
            raise ValueError("Email already taken by another user")
        update_doc["email"] = user_update.email
    if user_update.age is not None:
        update_doc["age"] = user_update.age
    if user_update.active is not None:
        update_doc["active"] = user_update.active
    
    if not update_doc:
        # No fields to update
        return await get_user_by_id(user_id)
    
    update_doc["updated_at"] = datetime.utcnow()
    
    # Update user
    result = await collection.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": update_doc}
    )
    
    if result.matched_count:
        return await get_user_by_id(user_id)
    return None

async def delete_user(user_id: str) -> bool:
    """Delete a user"""
    collection = get_user_collection()
    result = await collection.delete_one({"_id": ObjectId(user_id)})
    return result.deleted_count > 0

async def get_user_count() -> int:
    """Get total number of users"""
    collection = get_user_collection()
    return await collection.count_documents({})

async def search_users(query: str, skip: int = 0, limit: int = 100) -> List[UserResponse]:
    """Search users by name or email"""
    collection = get_user_collection()
    search_filter = {
        "$or": [
            {"name": {"$regex": query, "$options": "i"}},
            {"email": {"$regex": query, "$options": "i"}}
        ]
    }
    
    cursor = collection.find(search_filter).skip(skip).limit(limit)
    users = []
    
    async for user in cursor:
        users.append(UserResponse(**user))
    
    return users 