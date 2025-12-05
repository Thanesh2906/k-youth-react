#!/usr/bin/env python3
"""
MongoDB and FastAPI Tutorial - Example Runner
This script runs all examples in the correct order for learning
"""

import sys
import subprocess
import os
from pathlib import Path

def print_header(title: str):
    """Print a formatted header"""
    print("\n" + "=" * 60)
    print(f"🎯 {title}")
    print("=" * 60)

def print_section(title: str):
    """Print a formatted section"""
    print("\n" + "-" * 40)
    print(f"📋 {title}")
    print("-" * 40)

def run_python_script(script_path: str, description: str):
    """Run a Python script and handle errors"""
    print(f"\n🚀 Running: {description}")
    print(f"📁 Script: {script_path}")
    
    if not os.path.exists(script_path):
        print(f"❌ Script not found: {script_path}")
        return False
    
    try:
        result = subprocess.run([sys.executable, script_path], 
                              capture_output=False, 
                              text=True, 
                              timeout=60)
        
        if result.returncode == 0:
            print(f"✅ Completed successfully: {description}")
            return True
        else:
            print(f"❌ Script failed with return code: {result.returncode}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"⏰ Script timed out: {description}")
        return False
    except Exception as e:
        print(f"❌ Error running script: {e}")
        return False

def check_dependencies():
    """Check if required dependencies are installed"""
    print_section("Checking Dependencies")
    
    required_packages = [
        "pymongo",
        "fastapi",
        "uvicorn",
        "motor",
        "pydantic"
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} is missing")
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("📦 Install them with: pip install -r requirements.txt")
        return False
    
    print("\n🎉 All dependencies are installed!")
    return True

def check_mongodb():
    """Check if MongoDB is running"""
    print_section("Checking MongoDB Connection")
    
    try:
        import pymongo
        client = pymongo.MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=5000)
        client.admin.command('ping')
        client.close()
        print("✅ MongoDB is running and accessible")
        return True
    except Exception as e:
        print(f"❌ MongoDB connection failed: {e}")
        print("💡 Make sure MongoDB is running on localhost:27017")
        return False

def run_basic_examples():
    """Run basic MongoDB examples"""
    print_header("BASIC MONGODB EXAMPLES")
    
    examples = [
        ("01-mongodb-setup/connection_test.py", "MongoDB Connection Test"),
        ("02-basic-operations/crud_operations.py", "CRUD Operations Demo"),
        ("03-data-modeling/embedding_example.py", "Embedded Documents Demo"),
    ]
    
    for script_path, description in examples:
        if not run_python_script(script_path, description):
            print(f"⚠️  Skipping remaining examples due to failure")
            return False
        
        input("\n⏸️  Press Enter to continue to next example...")
    
    return True

def run_advanced_examples():
    """Run advanced MongoDB examples"""
    print_header("ADVANCED MONGODB EXAMPLES")
    
    print("📚 Advanced examples include:")
    print("  - Querying techniques")
    print("  - Indexing strategies")
    print("  - Aggregation pipelines")
    print("  - Performance optimization")
    
    print("\n💡 These examples are available in folders 04-06")
    print("   Run them individually to explore advanced features")
    
    return True

def run_fastapi_demo():
    """Demonstrate FastAPI integration"""
    print_header("FASTAPI INTEGRATION DEMO")
    
    print("🌐 FastAPI + MongoDB Integration")
    print("This demonstrates a complete web API with MongoDB backend")
    
    print("\n📋 To run the FastAPI demo:")
    print("1. Open a new terminal")
    print("2. Navigate to 07-fastapi-integration/")
    print("3. Run: uvicorn main:app --reload")
    print("4. Open browser: http://localhost:8000/docs")
    print("5. Test the API endpoints")
    
    choice = input("\n❓ Do you want to see the API test demo? (y/n): ").lower()
    if choice == 'y':
        print("\n🧪 Running API test demo...")
        print("💡 This will test the API endpoints (requires FastAPI server to be running)")
        
        # Note: This would require the FastAPI server to be running
        # For demo purposes, we'll just show the test script
        test_script = "07-fastapi-integration/test_api.py"
        if os.path.exists(test_script):
            print(f"📁 Test script available at: {test_script}")
            print("⚠️  Make sure FastAPI server is running first!")
        else:
            print("❌ Test script not found")
    
    return True

def show_project_structure():
    """Show the complete project structure"""
    print_header("PROJECT STRUCTURE")
    
    structure = """
📁 MongoDB and FastAPI Tutorial
├── 📄 README.md                     # Main documentation
├── 📄 requirements.txt              # Python dependencies
├── 📄 run_examples.py               # This script
│
├── 📁 01-mongodb-setup/             # MongoDB installation & setup
│   ├── 📄 README.md
│   └── 🐍 connection_test.py
│
├── 📁 02-basic-operations/          # CRUD operations
│   ├── 📄 README.md
│   └── 🐍 crud_operations.py
│
├── 📁 03-data-modeling/             # Document design patterns
│   ├── 📄 README.md
│   └── 🐍 embedding_example.py
│
├── 📁 04-querying/                  # Advanced queries
├── 📁 05-indexing/                  # Performance optimization
├── 📁 06-aggregation/               # Data aggregation
│
├── 📁 07-fastapi-integration/       # FastAPI + MongoDB
│   ├── 📄 README.md
│   ├── 🐍 main.py                   # FastAPI application
│   ├── 🐍 database.py               # Database connection
│   ├── 🐍 models.py                 # Pydantic models
│   ├── 🐍 crud.py                   # Database operations
│   └── 🐍 test_api.py               # API testing
│
└── 📁 08-real-world-project/        # Complete application
"""
    
    print(structure)

def main():
    """Main function to run all examples"""
    print("🎓 MongoDB and FastAPI Tutorial")
    print("=" * 60)
    print("Welcome to the comprehensive MongoDB and FastAPI learning experience!")
    print("This tutorial covers everything from basic setup to building complete web APIs.")
    
    # Show project structure
    show_project_structure()
    
    # Check system requirements
    if not check_dependencies():
        print("\n❌ Please install required dependencies first")
        return
    
    if not check_mongodb():
        print("\n❌ Please start MongoDB first")
        return
    
    print("\n🎯 LEARNING PATH")
    print("1. Basic MongoDB operations")
    print("2. Advanced MongoDB features")
    print("3. FastAPI integration")
    print("4. Real-world project")
    
    # Ask user what they want to run
    while True:
        print("\n📋 What would you like to do?")
        print("1. Run basic examples (recommended for beginners)")
        print("2. Show advanced examples info")
        print("3. FastAPI integration demo")
        print("4. Show all examples")
        print("5. Exit")
        
        choice = input("\n🤔 Enter your choice (1-5): ").strip()
        
        if choice == "1":
            run_basic_examples()
        elif choice == "2":
            run_advanced_examples()
        elif choice == "3":
            run_fastapi_demo()
        elif choice == "4":
            run_basic_examples()
            run_advanced_examples()
            run_fastapi_demo()
        elif choice == "5":
            print("\n👋 Thank you for using the MongoDB and FastAPI tutorial!")
            print("🎉 Keep coding and building amazing applications!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-5.")
    
    print("\n📚 Additional Resources:")
    print("• MongoDB Documentation: https://docs.mongodb.com/")
    print("• FastAPI Documentation: https://fastapi.tiangolo.com/")
    print("• PyMongo Documentation: https://pymongo.readthedocs.io/")
    print("• Motor Documentation: https://motor.readthedocs.io/")

if __name__ == "__main__":
    main() 