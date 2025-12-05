#!/usr/bin/env python3
"""
Complete CRUD Operations Example
A student management system demonstrating all MongoDB operations.
"""

from pymongo import MongoClient
from datetime import datetime
import json

class StudentManager:
    def __init__(self):
        """Initialize MongoDB connection and setup collection"""
        self.client = MongoClient('mongodb://localhost:27017/')
        self.db = self.client['school_database']
        self.students = self.db['students']
        
        # Clear existing data for demo
        self.students.delete_many({})
        print("🗑️  Cleared existing data for fresh demo")
    
    def create_students(self):
        """CREATE: Insert student documents"""
        print("\n📝 CREATE OPERATIONS")
        print("=" * 40)
        
        # Insert single student
        student1 = {
            "student_id": "S001",
            "name": "Alice Johnson",
            "age": 20,
            "email": "alice@university.edu",
            "major": "Computer Science",
            "gpa": 3.8,
            "courses": ["Python Programming", "Database Systems", "Web Development"],
            "address": {
                "street": "123 Main St",
                "city": "Boston",
                "state": "MA",
                "zip": "02101"
            },
            "enrollment_date": datetime(2023, 9, 1),
            "active": True
        }
        
        result = self.students.insert_one(student1)
        print(f"✅ Inserted student: {result.inserted_id}")
        
        # Insert multiple students
        students_batch = [
            {
                "student_id": "S002",
                "name": "Bob Smith",
                "age": 19,
                "email": "bob@university.edu",
                "major": "Mathematics",
                "gpa": 3.6,
                "courses": ["Calculus", "Linear Algebra", "Statistics"],
                "address": {
                    "street": "456 Oak Ave",
                    "city": "Cambridge",
                    "state": "MA",
                    "zip": "02139"
                },
                "enrollment_date": datetime(2023, 9, 1),
                "active": True
            },
            {
                "student_id": "S003",
                "name": "Carol Davis",
                "age": 21,
                "email": "carol@university.edu",
                "major": "Computer Science",
                "gpa": 3.9,
                "courses": ["Machine Learning", "Data Structures", "Algorithms"],
                "address": {
                    "street": "789 Pine Rd",
                    "city": "Somerville",
                    "state": "MA",
                    "zip": "02143"
                },
                "enrollment_date": datetime(2023, 9, 1),
                "active": True
            },
            {
                "student_id": "S004",
                "name": "David Wilson",
                "age": 22,
                "email": "david@university.edu",
                "major": "Physics",
                "gpa": 3.4,
                "courses": ["Quantum Mechanics", "Thermodynamics"],
                "address": {
                    "street": "321 Elm St",
                    "city": "Boston",
                    "state": "MA",
                    "zip": "02115"
                },
                "enrollment_date": datetime(2023, 9, 1),
                "active": False
            }
        ]
        
        result = self.students.insert_many(students_batch)
        print(f"✅ Inserted {len(result.inserted_ids)} students")
        
        # Show total count
        total = self.students.count_documents({})
        print(f"📊 Total students in database: {total}")
    
    def read_students(self):
        """READ: Query student documents"""
        print("\n📖 READ OPERATIONS")
        print("=" * 40)
        
        # Find all students
        print("📚 All Students:")
        all_students = self.students.find()
        for student in all_students:
            print(f"  - {student['name']} ({student['major']}) - GPA: {student['gpa']}")
        
        # Find one student
        print("\n🔍 Find one student:")
        one_student = self.students.find_one({"student_id": "S001"})
        if one_student:
            print(f"  Found: {one_student['name']}")
        
        # Find with conditions
        print("\n🎯 Computer Science students:")
        cs_students = self.students.find({"major": "Computer Science"})
        for student in cs_students:
            print(f"  - {student['name']} - GPA: {student['gpa']}")
        
        # Find with comparison operators
        print("\n🏆 Students with GPA > 3.7:")
        high_gpa = self.students.find({"gpa": {"$gt": 3.7}})
        for student in high_gpa:
            print(f"  - {student['name']} - GPA: {student['gpa']}")
        
        # Find with array conditions
        print("\n💻 Students taking Python Programming:")
        python_students = self.students.find({"courses": "Python Programming"})
        for student in python_students:
            print(f"  - {student['name']}")
        
        # Find with nested field conditions
        print("\n🏙️  Students from Boston:")
        boston_students = self.students.find({"address.city": "Boston"})
        for student in boston_students:
            print(f"  - {student['name']} - {student['address']['street']}")
        
        # Find with projection (specific fields only)
        print("\n📋 Student names and emails only:")
        name_email = self.students.find({}, {"name": 1, "email": 1, "_id": 0})
        for student in name_email:
            print(f"  - {student['name']}: {student['email']}")
    
    def update_students(self):
        """UPDATE: Modify student documents"""
        print("\n✏️  UPDATE OPERATIONS")
        print("=" * 40)
        
        # Update one student
        print("🔄 Updating Alice's GPA:")
        result = self.students.update_one(
            {"student_id": "S001"},
            {"$set": {"gpa": 3.9}}
        )
        print(f"✅ Modified {result.modified_count} document(s)")
        
        # Update with $inc operator
        print("\n📈 Increasing all students' age by 1:")
        result = self.students.update_many(
            {},
            {"$inc": {"age": 1}}
        )
        print(f"✅ Modified {result.modified_count} document(s)")
        
        # Update with $push (add to array)
        print("\n📚 Adding new course to Bob:")
        result = self.students.update_one(
            {"student_id": "S002"},
            {"$push": {"courses": "Advanced Statistics"}}
        )
        print(f"✅ Modified {result.modified_count} document(s)")
        
        # Update with $pull (remove from array)
        print("\n🗑️  Removing a course from Carol:")
        result = self.students.update_one(
            {"student_id": "S003"},
            {"$pull": {"courses": "Data Structures"}}
        )
        print(f"✅ Modified {result.modified_count} document(s)")
        
        # Update nested field
        print("\n🏠 Updating David's address:")
        result = self.students.update_one(
            {"student_id": "S004"},
            {"$set": {"address.city": "Newton", "address.zip": "02458"}}
        )
        print(f"✅ Modified {result.modified_count} document(s)")
        
        # Upsert (update or insert)
        print("\n🆕 Upsert new student:")
        result = self.students.update_one(
            {"student_id": "S005"},
            {"$set": {
                "name": "Eve Brown",
                "age": 20,
                "email": "eve@university.edu",
                "major": "Biology",
                "gpa": 3.7,
                "courses": ["Genetics", "Biochemistry"],
                "active": True
            }},
            upsert=True
        )
        print(f"✅ Upserted: {result.upserted_id}")
    
    def delete_students(self):
        """DELETE: Remove student documents"""
        print("\n🗑️  DELETE OPERATIONS")
        print("=" * 40)
        
        # Delete one student
        print("❌ Deleting inactive student:")
        result = self.students.delete_one({"active": False})
        print(f"✅ Deleted {result.deleted_count} document(s)")
        
        # Delete multiple students (be careful!)
        print("\n⚠️  Deleting students with GPA < 3.5:")
        result = self.students.delete_many({"gpa": {"$lt": 3.5}})
        print(f"✅ Deleted {result.deleted_count} document(s)")
        
        # Show remaining students
        print("\n📊 Remaining students:")
        remaining = self.students.find({}, {"name": 1, "gpa": 1, "_id": 0})
        for student in remaining:
            print(f"  - {student['name']} - GPA: {student['gpa']}")
        
        total = self.students.count_documents({})
        print(f"\n📈 Total students remaining: {total}")
    
    def advanced_queries(self):
        """Advanced query examples"""
        print("\n🚀 ADVANCED QUERIES")
        print("=" * 40)
        
        # Sorting
        print("📊 Students sorted by GPA (descending):")
        sorted_students = self.students.find().sort("gpa", -1)
        for student in sorted_students:
            print(f"  - {student['name']} - GPA: {student['gpa']}")
        
        # Limiting results
        print("\n🔝 Top 2 students by GPA:")
        top_students = self.students.find().sort("gpa", -1).limit(2)
        for student in top_students:
            print(f"  - {student['name']} - GPA: {student['gpa']}")
        
        # Counting
        cs_count = self.students.count_documents({"major": "Computer Science"})
        print(f"\n📊 Computer Science students: {cs_count}")
        
        # Distinct values
        majors = self.students.distinct("major")
        print(f"\n🎓 Available majors: {majors}")
    
    def cleanup(self):
        """Clean up resources"""
        self.client.close()
        print("\n🧹 Database connection closed")

def main():
    """Main function to demonstrate all CRUD operations"""
    print("🎓 Student Management System - MongoDB CRUD Demo")
    print("=" * 60)
    
    # Initialize the student manager
    manager = StudentManager()
    
    try:
        # Demonstrate all operations
        manager.create_students()
        manager.read_students()
        manager.update_students()
        manager.advanced_queries()
        manager.delete_students()
        
        print("\n🎉 CRUD operations completed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    
    finally:
        manager.cleanup()

if __name__ == "__main__":
    main() 