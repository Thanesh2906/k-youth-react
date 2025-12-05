#!/usr/bin/env python3
"""
MongoDB Connection Test
This script tests the connection to MongoDB and displays basic information.
"""

import pymongo
from pymongo import MongoClient
import sys

def test_connection():
    """Test MongoDB connection and display server information"""
    
    try:
        # Connect to MongoDB
        print("🔄 Connecting to MongoDB...")
        client = MongoClient('mongodb://localhost:27017/')
        
        # Test the connection
        client.admin.command('ping')
        print("✅ Successfully connected to MongoDB!")
        
        # Get server information
        server_info = client.server_info()
        print(f"📋 MongoDB Version: {server_info['version']}")
        print(f"🖥️  Server OS: {server_info['os']['name']} {server_info['os']['version']}")
        
        # List databases
        print("\n📚 Available Databases:")
        db_list = client.list_database_names()
        for db in db_list:
            print(f"  - {db}")
        
        # Create a test database and collection
        print("\n🧪 Creating test database...")
        test_db = client['test_database']
        test_collection = test_db['test_collection']
        
        # Insert a test document
        test_doc = {"message": "Hello MongoDB!", "test": True}
        result = test_collection.insert_one(test_doc)
        print(f"✅ Test document inserted with ID: {result.inserted_id}")
        
        # Read the test document
        found_doc = test_collection.find_one({"test": True})
        print(f"📖 Retrieved document: {found_doc}")
        
        # Clean up test data
        test_collection.delete_one({"test": True})
        client.drop_database('test_database')
        print("🧹 Test data cleaned up")
        
        # Close connection
        client.close()
        print("\n🎉 MongoDB is working correctly!")
        
    except pymongo.errors.ServerSelectionTimeoutError:
        print("❌ Error: Could not connect to MongoDB server")
        print("💡 Make sure MongoDB is running on localhost:27017")
        sys.exit(1)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("🔍 MongoDB Connection Test")
    print("=" * 30)
    test_connection() 