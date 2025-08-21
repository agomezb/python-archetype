"""Base command classes."""
from abc import ABC
from uuid import UUID, uuid4


class Command(ABC):
    """Base command class."""
    
    def __init__(self) -> None:
        self.command_id = uuid4()


class CommandResult:
    """Command execution result."""
    
    def __init__(self, success: bool, message: str = "", data: dict | None = None) -> None:
        self.success = success
        self.message = message
        self.data = data or {}
