#!/usr/bin/env python3
"""
Script to create a .env file for the MongoDB CRUD API
"""

import os

def create_env_file():
    """Create a .env file with default values"""
    env_content = """# MongoDB Configuration
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=mongodc_db

# API Configuration
API_TITLE=MongoDB CRUD API
API_VERSION=1.0.0
API_DESCRIPTION=A simple MongoDB CRUD API with FastAPI

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=true

# Security Configuration
SECRET_KEY=your-secret-key-change-this-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS Configuration
ALLOWED_ORIGINS=["*"]

# Environment
ENVIRONMENT=development

# Example MongoDB connection strings:
# Local MongoDB: mongodb://localhost:27017
# MongoDB Atlas: mongodb+srv://username:password@cluster.mongodb.net/database
# MongoDB with auth: mongodb://username:password@localhost:27017/database
"""
    
    env_file_path = ".env"
    
    if os.path.exists(env_file_path):
        print(f"⚠️  {env_file_path} already exists!")
        response = input("Do you want to overwrite it? (y/N): ")
        if response.lower() != 'y':
            print("❌ Cancelled. .env file not created.")
            return
    
    try:
        with open(env_file_path, 'w') as f:
            f.write(env_content)
        print(f"✅ Created {env_file_path} successfully!")
        print("\n📝 Next steps:")
        print("1. Edit the .env file with your MongoDB connection string")
        print("2. Update the SECRET_KEY for production use")
        print("3. Adjust other settings as needed")
        print("\n🚀 You can now run the application with: python main.py")
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")

if __name__ == "__main__":
    print("🔧 Creating .env file for MongoDB CRUD API...")
    create_env_file() 