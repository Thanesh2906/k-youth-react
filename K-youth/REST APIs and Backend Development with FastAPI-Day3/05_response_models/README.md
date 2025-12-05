# Response Models

This example demonstrates how to use response models and handle different status codes in FastAPI.

## What you'll learn:

- Response models with Pydantic
- HTTP status codes
- Error handling with HTTPException
- Custom response models
- List responses

## How to run:

```bash
cd 05_response_models
uvicorn main:app --reload
```

## Test the endpoints:

### Get all users

`GET /users` - Returns list of users

### Get single user

`GET /users/1` - Returns user with ID 1
`GET /users/999` - Returns 404 error

### Create user

```bash
POST /users
{
  "name": "Alice Johnson",
  "email": "alice@example.com"
}
```

### Update user

```bash
PUT /users/1
{
  "name": "John Updated",
  "email": "john.updated@example.com"
}
```

### Delete user

`DELETE /users/1` - Deletes user and returns success message

### Activate user

`GET /users/2/activate` - Activates inactive user
`GET /users/1/activate` - Returns 400 error (already active)

## Status codes you'll see:

- 200: Successful GET, PUT
- 201: Successful POST (created)
- 400: Bad request (validation error)
- 404: Resource not found
- 422: Validation error (automatic)
