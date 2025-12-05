# MongoDB CRUD API

A modern, well-structured MongoDB CRUD API built with FastAPI and Motor (async MongoDB driver).

## Project Structure

```
mongodc/
├── __init__.py                 # Package initialization
├── config.py                   # Configuration management
├── main.py                     # FastAPI application entry point
├── create_env.py              # Environment file creation utility
├── README.md                  # This file
├── models/                    # Data models
│   ├── __init__.py
│   └── user.py               # User Pydantic models
├── routers/                   # API route handlers
│   ├── __init__.py
│   └── users.py              # User API endpoints
├── services/                  # Business logic services
│   ├── __init__.py
│   ├── database.py           # Database connection management
│   ├── auth.py               # Authentication services
│   └── user_service.py       # User CRUD operations
└── utils/                     # Utility functions
    ├── __init__.py
    └── password.py           # Password hashing utilities
```

## Architecture Overview

### Models (`models/`)

- **user.py**: Contains Pydantic models for user data validation and serialization
  - `UserBase`: Base user model with common fields
  - `UserCreate`: Model for user creation (includes password)
  - `UserUpdate`: Model for user updates (optional fields)
  - `UserResponse`: Model for API responses (excludes password)
  - `UserInDB`: Model for database operations (includes password)
  - `PyObjectId`: Custom ObjectId type for MongoDB

### Routers (`routers/`)

- **users.py**: FastAPI router with all user-related endpoints
  - `POST /users/`: Create a new user
  - `GET /users/`: Get all users with pagination
  - `GET /users/search`: Search users by name or email
  - `GET /users/count`: Get total user count
  - `GET /users/{user_id}`: Get a specific user
  - `PUT /users/{user_id}`: Update a user
  - `DELETE /users/{user_id}`: Delete a user

### Services (`services/`)

- **database.py**: Database connection and collection management

  - `connect_to_mongo()`: Establish database connection
  - `close_mongo_connection()`: Close database connection
  - `get_user_collection()`: Get users collection reference

- **auth.py**: Authentication-related services

  - `get_user_by_email()`: Retrieve user by email (includes password)
  - `authenticate_user()`: Authenticate user credentials

- **user_service.py**: User CRUD operations
  - `create_user()`: Create a new user
  - `get_user_by_id()`: Get user by ID
  - `get_all_users()`: Get all users with pagination
  - `update_user()`: Update user information
  - `delete_user()`: Delete a user
  - `get_user_count()`: Get total user count
  - `search_users()`: Search users by query

### Utils (`utils/`)

- **password.py**: Password hashing utilities
  - `hash_password()`: Hash a plain text password
  - `verify_password()`: Verify password against hash

## Features

- ✅ **Async/Await Support**: Built with async/await for better performance
- ✅ **Data Validation**: Pydantic models for request/response validation
- ✅ **Password Security**: Bcrypt password hashing
- ✅ **Error Handling**: Comprehensive error handling with proper HTTP status codes
- ✅ **Pagination**: Built-in pagination for user listing
- ✅ **Search Functionality**: Search users by name or email
- ✅ **Configuration Management**: Environment-based configuration
- ✅ **CORS Support**: Cross-origin resource sharing enabled
- ✅ **API Documentation**: Auto-generated OpenAPI/Swagger docs
- ✅ **Health Checks**: Built-in health check endpoints

## Installation

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create environment file:

```bash
python mongodc/create_env.py
```

3. Configure your MongoDB connection in `.env` file

4. Run the application:

```bash
python -m mongodc.main
```

## Configuration

The application uses environment variables for configuration. Key settings include:

- `MONGODB_URL`: MongoDB connection string
- `DATABASE_NAME`: Database name
- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8000)
- `DEBUG`: Debug mode (default: False)
- `SECRET_KEY`: Secret key for JWT tokens
- `ENVIRONMENT`: Environment (development/staging/production)

## API Endpoints

### Users

- **POST** `/api/v1/users/` - Create user
- **GET** `/api/v1/users/` - List users (with pagination)
- **GET** `/api/v1/users/search?q=query` - Search users
- **GET** `/api/v1/users/count` - Get user count
- **GET** `/api/v1/users/{user_id}` - Get user by ID
- **PUT** `/api/v1/users/{user_id}` - Update user
- **DELETE** `/api/v1/users/{user_id}` - Delete user

### System

- **GET** `/` - API health check
- **GET** `/health` - Detailed health check
- **GET** `/docs` - Interactive API documentation

## Development

The project follows a clean architecture pattern with clear separation of concerns:

1. **Models**: Data structures and validation
2. **Routers**: HTTP request/response handling
3. **Services**: Business logic and data operations
4. **Utils**: Reusable utility functions
5. **Config**: Application configuration

This structure makes the codebase:

- Easy to test and maintain
- Scalable for future features
- Clear separation of responsibilities
- Reusable components

## Testing

Run tests with:

```bash
pytest
```

## Contributing

1. Follow the existing code structure
2. Add new models to `models/`
3. Add new routes to `routers/`
4. Add business logic to `services/`
5. Add utilities to `utils/`
6. Update documentation as needed
