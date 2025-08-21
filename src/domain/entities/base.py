"""Base entity class."""
from abc import ABC
from datetime import datetime
from typing import Any, Dict, List
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class DomainEvent(BaseModel):
    """Base domain event."""
    
    event_id: UUID = Field(default_factory=uuid4)
    occurred_at: datetime = Field(default_factory=datetime.utcnow)
    event_type: str
    aggregate_id: UUID
    version: int
    data: Dict[str, Any] = Field(default_factory=dict)


class Entity(ABC):
    """Base entity class with identity and domain events."""
    
    def __init__(self, entity_id: UUID | None = None) -> None:
        self._id = entity_id or uuid4()
        self._version = 1
        self._domain_events: List[DomainEvent] = []
    
    @property
    def id(self) -> UUID:
        """Entity unique identifier."""
        return self._id
    
    @property
    def version(self) -> int:
        """Entity version for optimistic locking."""
        return self._version
    
    def mark_events_as_committed(self) -> None:
        """Mark all domain events as committed."""
        self._domain_events.clear()
    
    def get_uncommitted_events(self) -> List[DomainEvent]:
        """Get all uncommitted domain events."""
        return self._domain_events.copy()
    
    def add_domain_event(self, event: DomainEvent) -> None:
        """Add a domain event."""
        self._domain_events.append(event)
    
    def increment_version(self) -> None:
        """Increment entity version."""
        self._version += 1
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Entity):
            return False
        return self._id == other._id
    
    def __hash__(self) -> int:
        return hash(self._id)
