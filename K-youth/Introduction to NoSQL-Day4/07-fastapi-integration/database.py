#!/usr/bin/env python3
"""
Database Configuration
MongoDB connection setup for FastAPI application
"""

import os
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import ConnectionFailure
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Database:
    client: AsyncIOMotorClient = None
    database = None

# Database instance
db = Database()

# Configuration
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "fastapi_school")
MAX_CONNECTIONS_COUNT = int(os.getenv("MAX_CONNECTIONS_COUNT", 10))
MIN_CONNECTIONS_COUNT = int(os.getenv("MIN_CONNECTIONS_COUNT", 10))

async def connect_to_mongo():
    """Create database connection"""
    try:
        logger.info("Connecting to MongoDB...")
        
        # Create MongoDB client
        db.client = AsyncIOMotorClient(
            MONGODB_URL,
            maxPoolSize=MAX_CONNECTIONS_COUNT,
            minPoolSize=MIN_CONNECTIONS_COUNT,
        )
        
        # Test the connection
        await db.client.admin.command('ping')
        
        # Get database
        db.database = db.client[DATABASE_NAME]
        
        logger.info(f"Successfully connected to MongoDB database: {DATABASE_NAME}")
        
        # Create indexes for better performance
        await create_indexes()
        
    except ConnectionFailure as e:
        logger.error(f"Could not connect to MongoDB: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error connecting to MongoDB: {e}")
        raise

async def close_mongo_connection():
    """Close database connection"""
    try:
        if db.client:
            logger.info("Closing MongoDB connection...")
            db.client.close()
            logger.info("MongoDB connection closed")
    except Exception as e:
        logger.error(f"Error closing MongoDB connection: {e}")

async def get_database():
    """Get database instance"""
    if not db.database:
        raise ConnectionError("Database not initialized. Call connect_to_mongo() first.")
    return db.database

async def create_indexes():
    """Create database indexes for better performance"""
    try:
        logger.info("Creating database indexes...")
        
        # Students collection indexes
        students_collection = db.database.students
        
        # Create indexes
        await students_collection.create_index("student_id", unique=True)
        await students_collection.create_index("email", unique=True)
        await students_collection.create_index("major")
        await students_collection.create_index("gpa")
        await students_collection.create_index([("name", "text"), ("email", "text")])
        
        logger.info("Database indexes created successfully")
        
    except Exception as e:
        logger.error(f"Error creating indexes: {e}")
        # Don't raise here as this is not critical for app startup

# Collection getters
async def get_students_collection():
    """Get students collection"""
    database = await get_database()
    return database.students

# Health check function
async def check_database_health():
    """Check if database is healthy"""
    try:
        if not db.client:
            return False
        
        # Simple ping to check connection
        await db.client.admin.command('ping')
        return True
        
    except Exception as e:
        logger.error(f"Database health check failed: {e}")
        return False

# Database statistics
async def get_database_stats():
    """Get database statistics"""
    try:
        database = await get_database()
        
        # Get collection stats
        students_count = await database.students.count_documents({})
        
        # Get database stats
        db_stats = await database.command("dbStats")
        
        return {
            "database_name": DATABASE_NAME,
            "students_count": students_count,
            "database_size": db_stats.get("dataSize", 0),
            "index_size": db_stats.get("indexSize", 0),
            "collections": db_stats.get("collections", 0)
        }
        
    except Exception as e:
        logger.error(f"Error getting database stats: {e}")
        return None 