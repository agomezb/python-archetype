"""User domain service."""
from typing import Optional

from ..entities.user import User
from ..repositories.user_repository import UserRepository


class UserDomainService:
    """User domain service."""
    
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository
    
    async def is_email_unique(self, email: str, exclude_user_id: Optional[str] = None) -> bool:
        """Check if email is unique."""
        existing_user = await self._user_repository.get_by_email(email)
        
        if existing_user is None:
            return True
        
        if exclude_user_id and str(existing_user.id) == exclude_user_id:
            return True
        
        return False
    
    async def validate_user_creation(self, name: str, email: str) -> None:
        """Validate user creation business rules."""
        if not name.strip():
            raise ValueError("User name cannot be empty")
        
        if len(name.strip()) < 2:
            raise ValueError("User name must be at least 2 characters long")
        
        if not await self.is_email_unique(email):
            raise ValueError(f"Email {email} is already taken")
