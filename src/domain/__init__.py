"""Domain layer package.

This package contains the core business logic following Domain-Driven Design principles:
- Entities: Business objects with identity
- Value Objects: Immutable objects without identity
- Repositories: Interfaces for data access
- Services: Domain logic that doesn't belong to entities
"""

# Export main domain types for convenient importing
from .entities.user import User
from .entities.base import Entity, DomainEvent
from .value_objects.user import Email, UserId
from .repositories.user_repository import UserRepository
from .services.user_service import UserDomainService

__all__ = [
    "User",
    "Entity", 
    "DomainEvent",
    "Email",
    "UserId", 
    "UserRepository",
    "UserDomainService",
]
