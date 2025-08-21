"""Email value object."""
import re
from typing import Self


class Email:
    """Email value object."""
    
    EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    
    def __init__(self, value: str) -> None:
        if not value:
            raise ValueError("Email cannot be empty")
        
        if not self.EMAIL_REGEX.match(value):
            raise ValueError(f"Invalid email format: {value}")
        
        self._value = value.lower().strip()
    
    @property
    def value(self) -> str:
        """Email value."""
        return self._value
    
    def __str__(self) -> str:
        return self._value
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Email):
            return False
        return self._value == other._value
    
    def __hash__(self) -> int:
        return hash(self._value)


class UserId:
    """User ID value object."""
    
    def __init__(self, value: str) -> None:
        if not value:
            raise ValueError("User ID cannot be empty")
        
        if not value.strip():
            raise ValueError("User ID cannot be whitespace")
        
        self._value = value.strip()
    
    @property
    def value(self) -> str:
        """User ID value."""
        return self._value
    
    def __str__(self) -> str:
        return self._value
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, UserId):
            return False
        return self._value == other._value
    
    def __hash__(self) -> int:
        return hash(self._value)
