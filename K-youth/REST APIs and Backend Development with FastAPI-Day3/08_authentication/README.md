# Authentication

This example demonstrates JWT-based authentication in FastAPI.

## What you'll learn:

- User registration and login
- JWT token creation and validation
- Protected routes
- Password hashing with bcrypt
- Role-based access control

## How to run:

```bash
cd 08_authentication
uvicorn main:app --reload
```

## Pre-configured users:

- Username: `admin`, Password: `admin123`
- Username: `john`, Password: `admin123`

## Test the authentication flow:

### 1. Register a new user

```bash
POST /register
{
  "username": "newuser",
  "email": "newuser@example.com",
  "full_name": "New User",
  "password": "mypassword"
}
```

### 2. Login to get token

```bash
POST /login
{
  "username": "admin",
  "password": "admin123"
}
```

### 3. Use token for protected routes

Copy the `access_token` from login response and use it in Authorization header:

```
Authorization: Bearer <your_access_token>
```

### 4. Test protected endpoints:

- `GET /profile` - Get current user profile
- `GET /protected` - Protected route
- `GET /admin` - Admin-only route (only works for admin user)

### 5. Public endpoints (no auth required):

- `GET /` - Welcome message
- `GET /public` - Public route

## How to test with curl:

```bash
# Login
curl -X POST "http://localhost:8000/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'

# Use token (replace TOKEN with actual token)
curl -X GET "http://localhost:8000/profile" \
  -H "Authorization: Bearer TOKEN"
```

## Security features:

- Password hashing with bcrypt
- JWT token expiration (30 minutes)
- Role-based access control
