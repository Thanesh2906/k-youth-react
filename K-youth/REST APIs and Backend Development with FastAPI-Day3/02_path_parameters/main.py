# 02_path_parameters/main.py
# Learning path parameters in FastAPI

from fastapi import FastAPI

app = FastAPI(
    title="Path Parameters Example",
    description="Learning FastAPI - Path Parameters",
    version="1.0.0"
)

# Simple path parameter
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id, "message": f"User {user_id} details"}

# String path parameter
@app.get("/items/{item_name}")
def get_item(item_name: str):
    return {"item_name": item_name, "message": f"Details for {item_name}"}

# Multiple path parameters
@app.get("/users/{user_id}/items/{item_id}")
def get_user_item(user_id: int, item_id: int):
    return {
        "user_id": user_id,
        "item_id": item_id,
        "message": f"Item {item_id} belongs to user {user_id}"
    }

# Path parameter with enum-like validation
@app.get("/categories/{category_type}")
def get_category(category_type: str):
    valid_categories = ["electronics", "clothing", "books", "food"]
    if category_type not in valid_categories:
        return {"error": f"Invalid category. Valid options: {valid_categories}"}
    return {"category": category_type, "message": f"Items in {category_type} category"}

# Boolean path parameter
@app.get("/products/{product_id}/active/{is_active}")
def get_product_status(product_id: int, is_active: bool):
    status = "active" if is_active else "inactive"
    return {
        "product_id": product_id,
        "is_active": is_active,
        "status": status,
        "message": f"Product {product_id} is {status}"
    }

# Run with: uvicorn main:app --reload 