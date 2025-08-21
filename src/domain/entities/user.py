"""User entity."""
from datetime import datetime
from typing import Optional
from uuid import UUID

from .base import DomainEvent, Entity


class UserCreatedEvent(DomainEvent):
    """User created domain event."""
    
    def __init__(self, user_id: UUID, name: str, email: str) -> None:
        super().__init__(
            event_type="UserCreated",
            aggregate_id=user_id,
            version=1,
            data={"name": name, "email": email}
        )


class UserUpdatedEvent(DomainEvent):
    """User updated domain event."""
    
    def __init__(self, user_id: UUID, name: str, email: str, version: int) -> None:
        super().__init__(
            event_type="UserUpdated",
            aggregate_id=user_id,
            version=version,
            data={"name": name, "email": email}
        )


class User(Entity):
    """User aggregate root."""
    
    def __init__(
        self,
        user_id: UUID | None = None,
        name: str = "",
        email: str = "",
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ) -> None:
        super().__init__(user_id)
        self._name = name
        self._email = email
        self._created_at = created_at or datetime.utcnow()
        self._updated_at = updated_at or datetime.utcnow()
    
    @property
    def name(self) -> str:
        """User name."""
        return self._name
    
    @property
    def email(self) -> str:
        """User email."""
        return self._email
    
    @property
    def created_at(self) -> datetime:
        """Creation timestamp."""
        return self._created_at
    
    @property
    def updated_at(self) -> datetime:
        """Last update timestamp."""
        return self._updated_at
    
    @classmethod
    def create(cls, name: str, email: str) -> "User":
        """Create a new user."""
        user = cls(name=name, email=email)
        user.add_domain_event(UserCreatedEvent(user.id, name, email))
        return user
    
    def update(self, name: str, email: str) -> None:
        """Update user information."""
        self._name = name
        self._email = email
        self._updated_at = datetime.utcnow()
        self.increment_version()
        self.add_domain_event(UserUpdatedEvent(self.id, name, email, self.version))
    
    def to_dict(self) -> dict:
        """Convert to dictionary representation."""
        return {
            "id": str(self.id),
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
            "version": self.version,
        }
