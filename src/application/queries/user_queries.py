"""User queries."""
from uuid import UUID

from .base import Query


class GetUserByIdQuery(Query):
    """Get user by ID query."""
    
    def __init__(self, user_id: UUID) -> None:
        super().__init__()
        self.user_id = user_id


class GetUserByEmailQuery(Query):
    """Get user by email query."""
    
    def __init__(self, email: str) -> None:
        super().__init__()
        self.email = email


class GetAllUsersQuery(Query):
    """Get all users query."""
    
    def __init__(self, limit: int = 100, offset: int = 0) -> None:
        super().__init__()
        self.limit = limit
        self.offset = offset
