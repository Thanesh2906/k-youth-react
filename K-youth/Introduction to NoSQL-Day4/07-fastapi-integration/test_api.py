#!/usr/bin/env python3
"""
API Test Script
Test the FastAPI application endpoints
"""

import asyncio
import aiohttp
import json
from typing import Dict, Any

class APITester:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def test_health_check(self):
        """Test health check endpoint"""
        print("🔍 Testing health check...")
        try:
            async with self.session.get(f"{self.base_url}/health") as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ Health check passed: {data}")
                else:
                    print(f"❌ Health check failed: {response.status}")
        except Exception as e:
            print(f"❌ Health check error: {e}")
    
    async def create_test_student(self) -> Dict[str, Any]:
        """Create a test student"""
        print("\n📝 Creating test student...")
        
        student_data = {
            "student_id": "TEST001",
            "name": "Alice Johnson",
            "email": "alice.test@university.edu",
            "age": 20,
            "major": "Computer Science",
            "gpa": 3.8,
            "courses": ["Python Programming", "Database Systems"],
            "address": {
                "street": "123 Test St",
                "city": "Boston",
                "state": "MA",
                "zip": "02101",
                "country": "USA"
            },
            "phone": "+1234567890",
            "active": True
        }
        
        try:
            async with self.session.post(
                f"{self.base_url}/students/",
                json=student_data
            ) as response:
                if response.status == 201:
                    data = await response.json()
                    print(f"✅ Student created: {data['name']} (ID: {data['id']})")
                    return data
                else:
                    error_data = await response.json()
                    print(f"❌ Failed to create student: {error_data}")
                    return {}
        except Exception as e:
            print(f"❌ Error creating student: {e}")
            return {}
    
    async def get_all_students(self):
        """Get all students"""
        print("\n📚 Getting all students...")
        
        try:
            async with self.session.get(f"{self.base_url}/students/") as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ Found {len(data)} students:")
                    for student in data:
                        print(f"  - {student['name']} ({student['major']}) - GPA: {student['gpa']}")
                else:
                    print(f"❌ Failed to get students: {response.status}")
        except Exception as e:
            print(f"❌ Error getting students: {e}")
    
    async def get_student_by_id(self, student_id: str):
        """Get a specific student"""
        print(f"\n🔍 Getting student by ID: {student_id}")
        
        try:
            async with self.session.get(f"{self.base_url}/students/{student_id}") as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ Found student: {data['name']} ({data['email']})")
                    return data
                elif response.status == 404:
                    print(f"❌ Student not found: {student_id}")
                else:
                    print(f"❌ Error getting student: {response.status}")
        except Exception as e:
            print(f"❌ Error getting student: {e}")
        return None
    
    async def update_student(self, student_id: str):
        """Update a student"""
        print(f"\n✏️  Updating student: {student_id}")
        
        update_data = {
            "gpa": 3.9,
            "courses": ["Advanced Python", "Machine Learning", "Data Structures"]
        }
        
        try:
            async with self.session.put(
                f"{self.base_url}/students/{student_id}",
                json=update_data
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ Student updated: GPA now {data['gpa']}")
                    return data
                elif response.status == 404:
                    print(f"❌ Student not found: {student_id}")
                else:
                    error_data = await response.json()
                    print(f"❌ Failed to update student: {error_data}")
        except Exception as e:
            print(f"❌ Error updating student: {e}")
        return None
    
    async def test_search_and_filter(self):
        """Test search and filtering"""
        print("\n🔍 Testing search and filtering...")
        
        # Search by name
        try:
            async with self.session.get(
                f"{self.base_url}/students/",
                params={"search": "Alice"}
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ Search 'Alice' found {len(data)} students")
        except Exception as e:
            print(f"❌ Search error: {e}")
        
        # Filter by major
        try:
            async with self.session.get(
                f"{self.base_url}/students/",
                params={"major": "Computer Science"}
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ Computer Science major: {len(data)} students")
        except Exception as e:
            print(f"❌ Filter error: {e}")
        
        # Filter by GPA range
        try:
            async with self.session.get(
                f"{self.base_url}/students/",
                params={"min_gpa": 3.5, "max_gpa": 4.0}
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ GPA 3.5-4.0 range: {len(data)} students")
        except Exception as e:
            print(f"❌ GPA filter error: {e}")
    
    async def get_statistics(self):
        """Get student statistics"""
        print("\n📊 Getting statistics...")
        
        try:
            async with self.session.get(f"{self.base_url}/students/stats/summary") as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ Statistics:")
                    print(f"  - Total students: {data['total_students']}")
                    print(f"  - Active students: {data['active_students']}")
                    print(f"  - Average GPA: {data['average_gpa']}")
                    print(f"  - Average age: {data['average_age']}")
                    print(f"  - Most popular major: {data['most_popular_major']}")
        except Exception as e:
            print(f"❌ Statistics error: {e}")
        
        try:
            async with self.session.get(f"{self.base_url}/students/stats/majors") as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ Major distribution:")
                    for major_info in data:
                        print(f"  - {major_info['major']}: {major_info['count']} ({major_info['percentage']}%)")
        except Exception as e:
            print(f"❌ Major distribution error: {e}")
    
    async def test_bulk_operations(self):
        """Test bulk operations"""
        print("\n📦 Testing bulk operations...")
        
        # Create multiple students
        students_data = [
            {
                "student_id": "BULK001",
                "name": "Bob Smith",
                "email": "bob.bulk@university.edu",
                "age": 19,
                "major": "Mathematics",
                "gpa": 3.6,
                "courses": ["Calculus", "Linear Algebra"],
                "active": True
            },
            {
                "student_id": "BULK002",
                "name": "Carol Davis",
                "email": "carol.bulk@university.edu",
                "age": 21,
                "major": "Physics",
                "gpa": 3.7,
                "courses": ["Quantum Mechanics", "Thermodynamics"],
                "active": True
            }
        ]
        
        try:
            async with self.session.post(
                f"{self.base_url}/students/bulk",
                json=students_data
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ Bulk created {len(data)} students")
                    return [student['id'] for student in data]
                else:
                    error_data = await response.json()
                    print(f"❌ Bulk creation failed: {error_data}")
        except Exception as e:
            print(f"❌ Bulk creation error: {e}")
        
        return []
    
    async def delete_student(self, student_id: str):
        """Delete a student"""
        print(f"\n🗑️  Deleting student: {student_id}")
        
        try:
            async with self.session.delete(f"{self.base_url}/students/{student_id}") as response:
                if response.status == 204:
                    print(f"✅ Student deleted successfully")
                elif response.status == 404:
                    print(f"❌ Student not found: {student_id}")
                else:
                    print(f"❌ Failed to delete student: {response.status}")
        except Exception as e:
            print(f"❌ Error deleting student: {e}")
    
    async def run_all_tests(self):
        """Run all tests"""
        print("🚀 Starting API Tests")
        print("=" * 50)
        
        # Test health check
        await self.test_health_check()
        
        # Create test student
        student = await self.create_test_student()
        if not student:
            print("❌ Cannot continue tests without creating a student")
            return
        
        student_id = student['id']
        
        # Test various operations
        await self.get_all_students()
        await self.get_student_by_id(student_id)
        await self.update_student(student_id)
        await self.test_search_and_filter()
        await self.get_statistics()
        
        # Test bulk operations
        bulk_ids = await self.test_bulk_operations()
        
        # Cleanup - delete test students
        await self.delete_student(student_id)
        for bulk_id in bulk_ids:
            await self.delete_student(bulk_id)
        
        print("\n🎉 All tests completed!")

async def main():
    """Main function to run tests"""
    print("🧪 FastAPI MongoDB Integration Tests")
    print("=" * 60)
    print("Make sure the FastAPI server is running on http://localhost:8000")
    print("Start it with: uvicorn main:app --reload")
    print()
    
    async with APITester() as tester:
        await tester.run_all_tests()

if __name__ == "__main__":
    asyncio.run(main()) 