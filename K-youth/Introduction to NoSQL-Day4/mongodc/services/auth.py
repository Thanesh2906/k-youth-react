from typing import Optional
from mongodc.models.user import UserInDB
from mongodc.utils.password import verify_password
from mongodc.services.database import get_user_collection

async def get_user_by_email(email: str) -> Optional[UserInDB]:
    """Get a user by email (includes password for authentication)"""
    collection = get_user_collection()
    user = await collection.find_one({"email": email})
    
    if user:
        return UserInDB(**user)
    return None

async def authenticate_user(email: str, password: str) -> Optional[UserInDB]:
    """Authenticate a user"""
    user = await get_user_by_email(email)
    if not user or not verify_password(password, user.password):
        return None
    return user 