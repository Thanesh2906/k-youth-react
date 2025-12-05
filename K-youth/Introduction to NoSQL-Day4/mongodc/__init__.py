"""
MongoDB CRUD API Package

A simple MongoDB CRUD API built with FastAPI and Motor.
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

from mongodc.main import app
from mongodc.config import get_settings
from mongodc.models.user import UserCreate, UserUpdate, UserResponse
from mongodc.services.database import connect_to_mongo, close_mongo_connection

__all__ = [
    "app",
    "get_settings", 
    "UserCreate",
    "UserUpdate", 
    "UserResponse",
    "connect_to_mongo",
    "close_mongo_connection"
] 