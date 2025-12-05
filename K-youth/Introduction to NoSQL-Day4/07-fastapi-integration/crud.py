#!/usr/bin/env python3
"""
CRUD Operations
Database operations for the FastAPI application
"""

from typing import List, Optional, Dict, Any
from datetime import datetime
from bson import ObjectId
from pymongo.errors import DuplicateKeyError
import re

from database import get_students_collection
from models import StudentCreate, StudentUpdate, StudentResponse, StudentStats, MajorDistribution

class StudentCRUD:
    """CRUD operations for students"""
    
    async def create_student(self, student: StudentCreate) -> StudentResponse:
        """Create a new student"""
        try:
            collection = await get_students_collection()
            
            # Convert to dict and add timestamps
            student_dict = student.dict()
            student_dict["created_at"] = datetime.now()
            student_dict["updated_at"] = datetime.now()
            
            # Insert the student
            result = await collection.insert_one(student_dict)
            
            # Retrieve the created student
            created_student = await collection.find_one({"_id": result.inserted_id})
            
            return StudentResponse(**created_student)
            
        except DuplicateKeyError as e:
            if "student_id" in str(e):
                raise ValueError(f"Student ID {student.student_id} already exists")
            elif "email" in str(e):
                raise ValueError(f"Email {student.email} already exists")
            else:
                raise ValueError("Duplicate key error")
        except Exception as e:
            raise Exception(f"Failed to create student: {str(e)}")
    
    async def get_student_by_id(self, student_id: str) -> Optional[StudentResponse]:
        """Get a student by MongoDB ObjectId"""
        try:
            collection = await get_students_collection()
            
            # Convert string to ObjectId
            if not ObjectId.is_valid(student_id):
                return None
            
            student = await collection.find_one({"_id": ObjectId(student_id)})
            
            if student:
                return StudentResponse(**student)
            return None
            
        except Exception as e:
            raise Exception(f"Failed to get student: {str(e)}")
    
    async def get_student_by_student_id(self, student_id: str) -> Optional[StudentResponse]:
        """Get a student by student_id field"""
        try:
            collection = await get_students_collection()
            
            student = await collection.find_one({"student_id": student_id})
            
            if student:
                return StudentResponse(**student)
            return None
            
        except Exception as e:
            raise Exception(f"Failed to get student: {str(e)}")
    
    async def get_students(
        self,
        skip: int = 0,
        limit: int = 10,
        search: Optional[str] = None,
        major: Optional[str] = None,
        min_gpa: Optional[float] = None,
        max_gpa: Optional[float] = None,
        active: Optional[bool] = None
    ) -> List[StudentResponse]:
        """Get students with filtering and pagination"""
        try:
            collection = await get_students_collection()
            
            # Build query filter
            query = {}
            
            # Search filter (name or email)
            if search:
                query["$or"] = [
                    {"name": {"$regex": search, "$options": "i"}},
                    {"email": {"$regex": search, "$options": "i"}}
                ]
            
            # Major filter
            if major:
                query["major"] = {"$regex": major, "$options": "i"}
            
            # GPA range filter
            if min_gpa is not None or max_gpa is not None:
                query["gpa"] = {}
                if min_gpa is not None:
                    query["gpa"]["$gte"] = min_gpa
                if max_gpa is not None:
                    query["gpa"]["$lte"] = max_gpa
            
            # Active status filter
            if active is not None:
                query["active"] = active
            
            # Execute query with pagination
            cursor = collection.find(query).skip(skip).limit(limit).sort("created_at", -1)
            students = await cursor.to_list(length=limit)
            
            return [StudentResponse(**student) for student in students]
            
        except Exception as e:
            raise Exception(f"Failed to get students: {str(e)}")
    
    async def update_student(self, student_id: str, student_update: StudentUpdate) -> Optional[StudentResponse]:
        """Update a student"""
        try:
            collection = await get_students_collection()
            
            # Convert string to ObjectId
            if not ObjectId.is_valid(student_id):
                return None
            
            # Build update document
            update_data = {}
            for field, value in student_update.dict(exclude_unset=True).items():
                if value is not None:
                    update_data[field] = value
            
            if not update_data:
                # No fields to update
                return await self.get_student_by_id(student_id)
            
            # Add updated timestamp
            update_data["updated_at"] = datetime.now()
            
            # Update the student
            result = await collection.update_one(
                {"_id": ObjectId(student_id)},
                {"$set": update_data}
            )
            
            if result.matched_count == 0:
                return None
            
            # Return updated student
            return await self.get_student_by_id(student_id)
            
        except DuplicateKeyError as e:
            if "email" in str(e):
                raise ValueError(f"Email already exists")
            else:
                raise ValueError("Duplicate key error")
        except Exception as e:
            raise Exception(f"Failed to update student: {str(e)}")
    
    async def delete_student(self, student_id: str) -> bool:
        """Delete a student"""
        try:
            collection = await get_students_collection()
            
            # Convert string to ObjectId
            if not ObjectId.is_valid(student_id):
                return False
            
            result = await collection.delete_one({"_id": ObjectId(student_id)})
            
            return result.deleted_count > 0
            
        except Exception as e:
            raise Exception(f"Failed to delete student: {str(e)}")
    
    async def get_student_statistics(self) -> StudentStats:
        """Get student statistics"""
        try:
            collection = await get_students_collection()
            
            # Aggregation pipeline for statistics
            pipeline = [
                {
                    "$group": {
                        "_id": None,
                        "total_students": {"$sum": 1},
                        "active_students": {
                            "$sum": {"$cond": [{"$eq": ["$active", True]}, 1, 0]}
                        },
                        "inactive_students": {
                            "$sum": {"$cond": [{"$eq": ["$active", False]}, 1, 0]}
                        },
                        "average_gpa": {"$avg": "$gpa"},
                        "average_age": {"$avg": "$age"}
                    }
                }
            ]
            
            stats_result = await collection.aggregate(pipeline).to_list(length=1)
            
            # Get most popular major
            major_pipeline = [
                {"$group": {"_id": "$major", "count": {"$sum": 1}}},
                {"$sort": {"count": -1}},
                {"$limit": 1}
            ]
            
            major_result = await collection.aggregate(major_pipeline).to_list(length=1)
            
            if stats_result:
                stats = stats_result[0]
                most_popular_major = major_result[0]["_id"] if major_result else "N/A"
                
                return StudentStats(
                    total_students=stats["total_students"],
                    active_students=stats["active_students"],
                    inactive_students=stats["inactive_students"],
                    average_gpa=round(stats["average_gpa"], 2) if stats["average_gpa"] else 0.0,
                    average_age=round(stats["average_age"], 1) if stats["average_age"] else 0.0,
                    most_popular_major=most_popular_major
                )
            else:
                return StudentStats(
                    total_students=0,
                    active_students=0,
                    inactive_students=0,
                    average_gpa=0.0,
                    average_age=0.0,
                    most_popular_major="N/A"
                )
                
        except Exception as e:
            raise Exception(f"Failed to get statistics: {str(e)}")
    
    async def get_majors_distribution(self) -> List[MajorDistribution]:
        """Get distribution of students by major"""
        try:
            collection = await get_students_collection()
            
            # Get total count for percentage calculation
            total_students = await collection.count_documents({})
            
            if total_students == 0:
                return []
            
            # Aggregation pipeline for major distribution
            pipeline = [
                {"$group": {"_id": "$major", "count": {"$sum": 1}}},
                {"$sort": {"count": -1}}
            ]
            
            results = await collection.aggregate(pipeline).to_list(length=None)
            
            distribution = []
            for result in results:
                percentage = (result["count"] / total_students) * 100
                distribution.append(MajorDistribution(
                    major=result["_id"],
                    count=result["count"],
                    percentage=round(percentage, 1)
                ))
            
            return distribution
            
        except Exception as e:
            raise Exception(f"Failed to get majors distribution: {str(e)}")
    
    async def create_students_bulk(self, students: List[StudentCreate]) -> List[StudentResponse]:
        """Create multiple students at once"""
        try:
            collection = await get_students_collection()
            
            # Prepare documents for insertion
            documents = []
            now = datetime.now()
            
            for student in students:
                student_dict = student.dict()
                student_dict["created_at"] = now
                student_dict["updated_at"] = now
                documents.append(student_dict)
            
            # Insert all documents
            result = await collection.insert_many(documents, ordered=False)
            
            # Retrieve created students
            created_students = await collection.find(
                {"_id": {"$in": result.inserted_ids}}
            ).to_list(length=None)
            
            return [StudentResponse(**student) for student in created_students]
            
        except Exception as e:
            raise Exception(f"Failed to create students in bulk: {str(e)}")
    
    async def delete_students_bulk(self, student_ids: List[str]) -> int:
        """Delete multiple students at once"""
        try:
            collection = await get_students_collection()
            
            # Convert string IDs to ObjectIds
            object_ids = []
            for student_id in student_ids:
                if ObjectId.is_valid(student_id):
                    object_ids.append(ObjectId(student_id))
            
            if not object_ids:
                return 0
            
            result = await collection.delete_many({"_id": {"$in": object_ids}})
            
            return result.deleted_count
            
        except Exception as e:
            raise Exception(f"Failed to delete students in bulk: {str(e)}")
    
    async def search_students(self, search_term: str) -> List[StudentResponse]:
        """Search students by text"""
        try:
            collection = await get_students_collection()
            
            # Text search query
            query = {"$text": {"$search": search_term}}
            
            # Execute search
            cursor = collection.find(query).sort([("score", {"$meta": "textScore"})])
            students = await cursor.to_list(length=None)
            
            return [StudentResponse(**student) for student in students]
            
        except Exception as e:
            raise Exception(f"Failed to search students: {str(e)}") 