# 03_query_parameters/main.py
# Learning query parameters in FastAPI

from fastapi import FastAPI
from typing import Optional

app = FastAPI(
    title="Query Parameters Example",
    description="Learning FastAPI - Query Parameters",
    version="1.0.0"
)

# Simple query parameter
@app.get("/search")
def search_items(q: str):
    return {"query": q, "message": f"Searching for: {q}"}

# Optional query parameter
@app.get("/users")
def get_users(active: Optional[bool] = None):
    if active is None:
        return {"message": "Getting all users"}
    return {"active": active, "message": f"Getting {'active' if active else 'inactive'} users"}

# Query parameter with default value
@app.get("/items")
def get_items(skip: int = 0, limit: int = 10):
    return {
        "skip": skip,
        "limit": limit,
        "message": f"Getting items {skip} to {skip + limit}"
    }

# Multiple query parameters
@app.get("/products")
def get_products(
    category: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    in_stock: bool = True
):
    filters = {
        "category": category,
        "min_price": min_price,
        "max_price": max_price,
        "in_stock": in_stock
    }
    return {
        "filters": filters,
        "message": "Filtering products with given criteria"
    }

# Query parameter with list values
@app.get("/tags")
def get_items_by_tags(tags: Optional[str] = None):
    if tags:
        tag_list = tags.split(",")
        return {"tags": tag_list, "message": f"Items with tags: {tag_list}"}
    return {"message": "No tags provided"}

# Mixed path and query parameters
@app.get("/users/{user_id}/posts")
def get_user_posts(
    user_id: int,
    published: bool = True,
    limit: int = 5
):
    return {
        "user_id": user_id,
        "published": published,
        "limit": limit,
        "message": f"Getting {limit} {'published' if published else 'draft'} posts for user {user_id}"
    }

# Run with: uvicorn main:app --reload 