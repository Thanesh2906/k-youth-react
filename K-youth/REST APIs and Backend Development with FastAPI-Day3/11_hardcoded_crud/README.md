# Hardcoded CRUD Operations with FastAPI

This example demonstrates complete CRUD (Create, Read, Update, Delete) operations using FastAPI with hardcoded database values stored in memory.

## Features

- **Complete CRUD Operations** for user management
- **Hardcoded Database** with 5 pre-populated users
- **Input Validation** using Pydantic models
- **Error Handling** with proper HTTP status codes
- **Filtering and Pagination** for listing users
- **Search Functionality** across multiple fields
- **Statistics and Analytics** endpoints
- **Role-based and Status-based** filtering
- **Enum Support** for user roles and statuses

## Hardcoded Database

The application includes 5 pre-populated users with different roles and statuses:

1. **admin** - System Administrator (admin, active)
2. **john_doe** - John Doe (user, active)
3. **jane_smith** - Jane Smith (moderator, active)
4. **bob_wilson** - Bob Wilson (user, inactive)
5. **alice_brown** - Alice Brown (user, suspended)

## User Model

Each user has the following fields:

- `id`: Unique identifier (auto-generated)
- `username`: Unique username
- `email`: Unique email address
- `full_name`: User's full name
- `password`: User's password
- `role`: User role (admin, user, moderator)
- `status`: User status (active, inactive, suspended)
- `created_at`: Account creation timestamp
- `updated_at`: Last update timestamp
- `last_login`: Last login timestamp (optional)

## Installation and Setup

1. Navigate to the project directory:

```bash
cd "11_hardcoded_crud"
```

2. Install dependencies (if not already installed):

```bash
pip install fastapi uvicorn
```

3. Run the application:

```bash
uvicorn main:app --reload
```

4. Open your browser and go to:

- API Documentation: http://localhost:8000/docs
- Alternative Documentation: http://localhost:8000/redoc
- Root Endpoint: http://localhost:8000/

## API Endpoints

### Basic CRUD Operations

#### 1. Create User (POST /users)

Creates a new user with validation for unique username and email.

**Request Body:**

```json
{
  "username": "new_user",
  "email": "new_user@example.com",
  "full_name": "New User",
  "password": "securepassword",
  "role": "user",
  "status": "active"
}
```

**Response:** Returns the created user with ID and timestamps.

#### 2. Get All Users (GET /users)

Retrieves all users with optional filtering and pagination.

**Query Parameters:**

- `skip`: Number of users to skip (default: 0)
- `limit`: Maximum number of users to return (default: 10)
- `role`: Filter by user role (admin, user, moderator)
- `status`: Filter by user status (active, inactive, suspended)
- `search`: Search in username, email, or full_name

**Examples:**

```
GET /users
GET /users?role=admin
GET /users?status=active&limit=5
GET /users?search=john
```

#### 3. Get User by ID (GET /users/{user_id})

Retrieves a specific user by their ID.

**Example:**

```
GET /users/1
```

#### 4. Update User (PUT /users/{user_id})

Updates an existing user. Only provided fields will be updated.

**Request Body (partial update):**

```json
{
  "full_name": "Updated Name",
  "status": "inactive"
}
```

#### 5. Delete User (DELETE /users/{user_id})

Deletes a user by their ID.

**Example:**

```
DELETE /users/1
```

### Additional Endpoints

#### 6. Search Users (GET /users/search/{query})

Search users by username, email, or full name.

**Example:**

```
GET /users/search/john
```

#### 7. Get User Statistics (GET /users/stats)

Returns comprehensive statistics about users.

**Response includes:**

- Total user count
- Role distribution
- Status distribution
- Recent users
- Recent logins

#### 8. Get Users by Role (GET /users/role/{role})

Get all users with a specific role.

**Examples:**

```
GET /users/role/admin
GET /users/role/user
GET /users/role/moderator
```

#### 9. Get Users by Status (GET /users/status/{status})

Get all users with a specific status.

**Examples:**

```
GET /users/status/active
GET /users/status/inactive
GET /users/status/suspended
```

#### 10. Update User Status (PATCH /users/{user_id}/status)

Update only the status of a specific user.

**Request Body:**

```json
"active"
```

## Testing the API

### Using curl

1. **Get all users:**

```bash
curl -X GET "http://localhost:8000/users"
```

2. **Create a new user:**

```bash
curl -X POST "http://localhost:8000/users" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "test_user",
    "email": "test@example.com",
    "full_name": "Test User",
    "password": "testpass123",
    "role": "user",
    "status": "active"
  }'
```

3. **Get user by ID:**

```bash
curl -X GET "http://localhost:8000/users/1"
```

4. **Update user:**

```bash
curl -X PUT "http://localhost:8000/users/1" \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Updated Admin Name"
  }'
```

5. **Delete user:**

```bash
curl -X DELETE "http://localhost:8000/users/1"
```

### Using Python requests

```python
import requests

base_url = "http://localhost:8000"

# Get all users
response = requests.get(f"{base_url}/users")
print(response.json())

# Create new user
new_user = {
    "username": "api_user",
    "email": "api@example.com",
    "full_name": "API User",
    "password": "apipass123",
    "role": "user",
    "status": "active"
}
response = requests.post(f"{base_url}/users", json=new_user)
print(response.json())

# Get user statistics
response = requests.get(f"{base_url}/users/stats")
print(response.json())
```

## Error Handling

The API includes comprehensive error handling:

- **400 Bad Request**: Invalid input data or duplicate username/email
- **404 Not Found**: User not found
- **422 Unprocessable Entity**: Invalid data format

## Data Validation

The API uses Pydantic models for:

- Input validation
- Type checking
- Automatic documentation generation
- Response serialization

## Key Features Demonstrated

1. **In-Memory Database**: Uses Python lists and dictionaries
2. **Pydantic Models**: For request/response validation
3. **Enum Support**: For role and status fields
4. **Helper Functions**: For common database operations
5. **Error Handling**: Proper HTTP status codes and messages
6. **Filtering**: Multiple ways to filter and search data
7. **Pagination**: Skip and limit parameters
8. **Timestamps**: Automatic creation and update timestamps

## Next Steps

This example provides a solid foundation for understanding CRUD operations. In a real application, you would:

1. Replace the in-memory database with a real database (PostgreSQL, MySQL, etc.)
2. Add authentication and authorization
3. Implement password hashing
4. Add more sophisticated validation
5. Include logging and monitoring
6. Add rate limiting and security measures

## Run the Application

```bash
uvicorn main:app --reload
```

Visit http://localhost:8000/docs to explore the interactive API documentation!
