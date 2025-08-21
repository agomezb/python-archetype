"""Base handler interfaces."""
from abc import ABC, abstractmethod
from typing import TypeVar

from ..commands.base import Command, CommandResult
from ..queries.base import Query, QueryResult

TCommand = TypeVar("TCommand", bound=Command)
TQuery = TypeVar("TQuery", bound=Query)


class CommandHandler(ABC):
    """Base command handler interface."""
    
    @abstractmethod
    async def handle(self, command: TCommand) -> CommandResult:
        """Handle command."""
        pass


class QueryHandler(ABC):
    """Base query handler interface."""
    
    @abstractmethod
    async def handle(self, query: TQuery) -> QueryResult:
        """Handle query."""
        pass
