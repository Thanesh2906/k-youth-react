from pydantic import Field
from pydantic_settings import BaseSettings
from typing import Optional, List
import os

class Settings(BaseSettings):
    # MongoDB Configuration
    mongodb_url: str = Field(
        default="mongodb+srv://sthaneshvaran:2DH9LGrTQAO96GKw@cluster0.epvbafm.mongodb.net/",
        env="MONGODB_URL",
        description="MongoDB connection string"
    )
    
    database_name: str = Field(
        default="mongodc_db",
        env="DATABASE_NAME",
        description="MongoDB database name"
    )
    
    # API Configuration
    api_title: str = Field(
        default="MongoDB CRUD API",
        env="API_TITLE",
        description="API title"
    )
    
    api_version: str = Field(
        default="1.0.0",
        env="API_VERSION",
        description="API version"
    )
    
    api_description: str = Field(
        default="A simple MongoDB CRUD API with FastAPI",
        env="API_DESCRIPTION",
        description="API description"
    )
    
    # Server Configuration
    host: str = Field(
        default="0.0.0.0",
        env="HOST",
        description="Server host"
    )
    
    port: int = Field(
        default=8000,
        env="PORT",
        description="Server port"
    )
    
    debug: bool = Field(
        default=False,
        env="DEBUG",
        description="Debug mode"
    )
    
    # Security Configuration
    secret_key: str = Field(
        default="your-secret-key-change-this-in-production",
        env="SECRET_KEY",
        description="Secret key for JWT tokens"
    )
    
    access_token_expire_minutes: int = Field(
        default=30,
        env="ACCESS_TOKEN_EXPIRE_MINUTES",
        description="Access token expiration time in minutes"
    )
    
    # CORS Configuration
    allowed_origins: List[str] = Field(
        default=["*"],
        env="ALLOWED_ORIGINS",
        description="Allowed CORS origins"
    )
    
    # Environment
    environment: str = Field(
        default="development",
        env="ENVIRONMENT",
        description="Environment (development, staging, production)"
    )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

# Global settings instance
_settings: Optional[Settings] = None

def get_settings() -> Settings:
    """Get application settings (singleton pattern)"""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings

def reload_settings():
    """Reload settings from environment"""
    global _settings
    _settings = None
    return get_settings()

# Configuration validation
def validate_config():
    """Validate configuration settings"""
    settings = get_settings()
    errors = []
    
    # Check MongoDB URL
    if not settings.mongodb_url:
        errors.append("MONGODB_URL is required")
    
    # Check database name
    if not settings.database_name:
        errors.append("DATABASE_NAME is required")
    
    # Check secret key in production
    if settings.environment == "production" and settings.secret_key == "your-secret-key-change-this-in-production":
        errors.append("SECRET_KEY must be changed in production")
    
    if errors:
        raise ValueError(f"Configuration errors: {', '.join(errors)}")
    
    return True

# Development/Testing helpers
def is_development() -> bool:
    """Check if running in development mode"""
    return get_settings().environment == "development"

def is_production() -> bool:
    """Check if running in production mode"""
    return get_settings().environment == "production"

def is_debug() -> bool:
    """Check if debug mode is enabled"""
    return get_settings().debug 