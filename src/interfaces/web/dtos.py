"""Request and response DTOs."""
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class CreateUserRequest(BaseModel):
    """Create user request DTO."""
    
    name: str = Field(..., min_length=2, max_length=100, description="User name")
    email: EmailStr = Field(..., description="User email address")


class UpdateUserRequest(BaseModel):
    """Update user request DTO."""
    
    name: str = Field(..., min_length=2, max_length=100, description="User name")
    email: EmailStr = Field(..., description="User email address")


class UserResponse(BaseModel):
    """User response DTO."""
    
    id: str = Field(..., description="User ID")
    name: str = Field(..., description="User name")
    email: str = Field(..., description="User email")
    created_at: str = Field(..., description="Creation timestamp")
    updated_at: str = Field(..., description="Last update timestamp")
    version: int = Field(..., description="Entity version")


class UsersListResponse(BaseModel):
    """Users list response DTO."""
    
    users: list[UserResponse] = Field(..., description="List of users")
    total: int = Field(..., description="Total number of users")
    page: int = Field(..., description="Current page")
    page_size: int = Field(..., description="Page size")
    total_pages: int = Field(..., description="Total pages")


class ErrorResponse(BaseModel):
    """Error response DTO."""
    
    success: bool = Field(False, description="Success status")
    message: str = Field(..., description="Error message")
    details: Optional[dict] = Field(None, description="Additional error details")


class SuccessResponse(BaseModel):
    """Success response DTO."""
    
    success: bool = Field(True, description="Success status")
    message: str = Field(..., description="Success message")
    data: Optional[dict] = Field(None, description="Response data")
