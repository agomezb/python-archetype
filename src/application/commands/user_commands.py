"""User commands."""
from uuid import UUID

from .base import Command


class CreateUserCommand(Command):
    """Create user command."""
    
    def __init__(self, name: str, email: str) -> None:
        super().__init__()
        self.name = name
        self.email = email


class UpdateUserCommand(Command):
    """Update user command."""
    
    def __init__(self, user_id: UUID, name: str, email: str) -> None:
        super().__init__()
        self.user_id = user_id
        self.name = name
        self.email = email


class DeleteUserCommand(Command):
    """Delete user command."""
    
    def __init__(self, user_id: UUID) -> None:
        super().__init__()
        self.user_id = user_id
