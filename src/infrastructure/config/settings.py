"""Application settings."""
import os
from typing import Optional

from pydantic import BaseModel
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""
    
    # App settings
    app_name: str = "python-microservice-archetype"
    app_version: str = "0.1.0"
    debug: bool = False
    
    # Database settings
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "microservice_db"
    
    # Logging
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


def get_settings() -> Settings:
    """Get application settings."""
    return Settings()
