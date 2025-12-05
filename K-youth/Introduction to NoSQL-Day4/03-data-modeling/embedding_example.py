#!/usr/bin/env python3
"""
Embedding Example - Blog System
Demonstrates embedded document patterns in MongoDB
"""

from pymongo import MongoClient
from datetime import datetime, timedelta
from bson import ObjectId

class BlogSystem:
    def __init__(self):
        """Initialize MongoDB connection"""
        self.client = MongoClient('mongodb://localhost:27017/')
        self.db = self.client['blog_database']
        self.posts = self.db['posts']
        
        # Clear existing data
        self.posts.delete_many({})
        print("🗑️  Cleared existing data for fresh demo")
    
    def create_embedded_blog_posts(self):
        """Create blog posts with embedded comments and tags"""
        print("\n📝 CREATING BLOG POSTS WITH EMBEDDED DATA")
        print("=" * 50)
        
        # Blog post with embedded comments
        blog_post1 = {
            "title": "Introduction to MongoDB",
            "content": "MongoDB is a NoSQL database that stores data in flexible, JSON-like documents...",
            "author": {
                "name": "John Doe",
                "email": "john@example.com",
                "bio": "Full-stack developer with 5 years experience"
            },
            "tags": ["mongodb", "nosql", "database", "tutorial"],
            "category": "Technology",
            "published_date": datetime.now(),
            "status": "published",
            "view_count": 0,
            "comments": [
                {
                    "comment_id": ObjectId(),
                    "author": "Alice Smith",
                    "email": "alice@example.com",
                    "content": "Great introduction! Very helpful for beginners.",
                    "date": datetime.now() - timedelta(days=1),
                    "likes": 5,
                    "replies": [
                        {
                            "reply_id": ObjectId(),
                            "author": "Bob Johnson",
                            "content": "I agree! Looking forward to more tutorials.",
                            "date": datetime.now() - timedelta(hours=12)
                        }
                    ]
                },
                {
                    "comment_id": ObjectId(),
                    "author": "Charlie Brown",
                    "email": "charlie@example.com",
                    "content": "Could you cover indexing in the next post?",
                    "date": datetime.now() - timedelta(hours=6),
                    "likes": 3,
                    "replies": []
                }
            ],
            "metadata": {
                "seo_title": "MongoDB Tutorial - Complete Guide",
                "meta_description": "Learn MongoDB basics with this comprehensive tutorial",
                "featured_image": "mongodb-intro.jpg",
                "reading_time": 8
            }
        }
        
        blog_post2 = {
            "title": "Advanced MongoDB Queries",
            "content": "Learn advanced querying techniques including aggregation pipelines...",
            "author": {
                "name": "Jane Wilson",
                "email": "jane@example.com",
                "bio": "Database architect and MongoDB expert"
            },
            "tags": ["mongodb", "queries", "aggregation", "advanced"],
            "category": "Technology",
            "published_date": datetime.now() - timedelta(days=2),
            "status": "published",
            "view_count": 0,
            "comments": [
                {
                    "comment_id": ObjectId(),
                    "author": "David Lee",
                    "email": "david@example.com",
                    "content": "The aggregation examples are excellent!",
                    "date": datetime.now() - timedelta(hours=3),
                    "likes": 8,
                    "replies": []
                }
            ],
            "metadata": {
                "seo_title": "Advanced MongoDB Queries - Expert Guide",
                "meta_description": "Master advanced MongoDB querying techniques",
                "featured_image": "mongodb-advanced.jpg",
                "reading_time": 12
            }
        }
        
        # Insert blog posts
        result = self.posts.insert_many([blog_post1, blog_post2])
        print(f"✅ Created {len(result.inserted_ids)} blog posts")
        
        # Display created posts
        for post in self.posts.find({}, {"title": 1, "author.name": 1, "comments": 1}):
            print(f"📄 {post['title']} by {post['author']['name']}")
            print(f"   💬 {len(post['comments'])} comments")
    
    def query_embedded_data(self):
        """Query embedded documents"""
        print("\n🔍 QUERYING EMBEDDED DATA")
        print("=" * 30)
        
        # Find posts by author name
        print("👤 Posts by John Doe:")
        johns_posts = self.posts.find({"author.name": "John Doe"})
        for post in johns_posts:
            print(f"  - {post['title']}")
        
        # Find posts with specific tags
        print("\n🏷️  Posts tagged with 'tutorial':")
        tutorial_posts = self.posts.find({"tags": "tutorial"})
        for post in tutorial_posts:
            print(f"  - {post['title']}")
        
        # Find posts with comments by specific author
        print("\n💬 Posts with comments by Alice Smith:")
        alice_comments = self.posts.find({"comments.author": "Alice Smith"})
        for post in alice_comments:
            print(f"  - {post['title']}")
        
        # Find posts with reading time > 10 minutes
        print("\n⏱️  Posts with reading time > 10 minutes:")
        long_posts = self.posts.find({"metadata.reading_time": {"$gt": 10}})
        for post in long_posts:
            print(f"  - {post['title']} ({post['metadata']['reading_time']} min)")
        
        # Find posts with comments having replies
        print("\n🔄 Posts with comment replies:")
        posts_with_replies = self.posts.find({"comments.replies": {"$ne": []}})
        for post in posts_with_replies:
            print(f"  - {post['title']}")
    
    def update_embedded_data(self):
        """Update embedded documents"""
        print("\n✏️  UPDATING EMBEDDED DATA")
        print("=" * 30)
        
        # Update author bio
        print("📝 Updating author bio:")
        result = self.posts.update_one(
            {"author.name": "John Doe"},
            {"$set": {"author.bio": "Senior full-stack developer with 6 years experience"}}
        )
        print(f"✅ Updated {result.modified_count} document(s)")
        
        # Add a new tag
        print("\n🏷️  Adding new tag:")
        result = self.posts.update_one(
            {"title": "Introduction to MongoDB"},
            {"$push": {"tags": "beginner-friendly"}}
        )
        print(f"✅ Updated {result.modified_count} document(s)")
        
        # Update comment likes
        print("\n👍 Updating comment likes:")
        result = self.posts.update_one(
            {"comments.author": "Alice Smith"},
            {"$inc": {"comments.$.likes": 2}}
        )
        print(f"✅ Updated {result.modified_count} document(s)")
        
        # Add a new comment
        print("\n💬 Adding new comment:")
        new_comment = {
            "comment_id": ObjectId(),
            "author": "Eve Davis",
            "email": "eve@example.com",
            "content": "Thanks for the detailed explanation!",
            "date": datetime.now(),
            "likes": 0,
            "replies": []
        }
        
        result = self.posts.update_one(
            {"title": "Introduction to MongoDB"},
            {"$push": {"comments": new_comment}}
        )
        print(f"✅ Added comment to {result.modified_count} document(s)")
        
        # Update metadata
        print("\n📊 Updating metadata:")
        result = self.posts.update_one(
            {"title": "Introduction to MongoDB"},
            {"$set": {"metadata.reading_time": 9}}
        )
        print(f"✅ Updated {result.modified_count} document(s)")
    
    def aggregation_on_embedded_data(self):
        """Perform aggregation on embedded data"""
        print("\n📊 AGGREGATION ON EMBEDDED DATA")
        print("=" * 35)
        
        # Count total comments across all posts
        pipeline = [
            {"$project": {"title": 1, "comment_count": {"$size": "$comments"}}},
            {"$group": {"_id": None, "total_comments": {"$sum": "$comment_count"}}}
        ]
        
        result = list(self.posts.aggregate(pipeline))
        if result:
            print(f"💬 Total comments across all posts: {result[0]['total_comments']}")
        
        # Get most popular tags
        pipeline = [
            {"$unwind": "$tags"},
            {"$group": {"_id": "$tags", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}},
            {"$limit": 3}
        ]
        
        print("\n🏷️  Most popular tags:")
        for tag_info in self.posts.aggregate(pipeline):
            print(f"  - {tag_info['_id']}: {tag_info['count']} posts")
        
        # Get posts with their comment statistics
        pipeline = [
            {
                "$project": {
                    "title": 1,
                    "author": "$author.name",
                    "total_comments": {"$size": "$comments"},
                    "total_likes": {"$sum": "$comments.likes"}
                }
            },
            {"$sort": {"total_likes": -1}}
        ]
        
        print("\n📈 Posts with comment statistics:")
        for post_stat in self.posts.aggregate(pipeline):
            print(f"  - {post_stat['title']}: {post_stat['total_comments']} comments, {post_stat['total_likes']} likes")
    
    def advantages_and_considerations(self):
        """Display advantages and considerations of embedding"""
        print("\n✅ ADVANTAGES OF EMBEDDING")
        print("=" * 30)
        print("• Atomic operations - all related data in one document")
        print("• Better performance for reads - no joins needed")
        print("• Simpler queries for related data")
        print("• Maintains data locality")
        
        print("\n⚠️  CONSIDERATIONS")
        print("=" * 20)
        print("• Document size limit (16MB)")
        print("• Potential data duplication")
        print("• Updates may require updating multiple documents")
        print("• Growing arrays can cause performance issues")
        
        print("\n🎯 BEST PRACTICES")
        print("=" * 20)
        print("• Use embedding for one-to-few relationships")
        print("• Embed data that is accessed together")
        print("• Consider document growth patterns")
        print("• Use arrays for bounded lists")
    
    def cleanup(self):
        """Clean up resources"""
        self.client.close()
        print("\n🧹 Database connection closed")

def main():
    """Main function to demonstrate embedded document patterns"""
    print("📝 Blog System - Embedded Document Patterns")
    print("=" * 50)
    
    blog_system = BlogSystem()
    
    try:
        blog_system.create_embedded_blog_posts()
        blog_system.query_embedded_data()
        blog_system.update_embedded_data()
        blog_system.aggregation_on_embedded_data()
        blog_system.advantages_and_considerations()
        
        print("\n🎉 Embedded document patterns demo completed!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    
    finally:
        blog_system.cleanup()

if __name__ == "__main__":
    main() 