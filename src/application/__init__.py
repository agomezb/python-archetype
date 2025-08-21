"""Application layer package.

This package contains the application services, use cases, and CQRS implementation:
- Commands: Write operations that change system state
- Queries: Read operations that return data
- Handlers: Process commands and queries
- Services: Application-level orchestration
"""

# Export CQRS types for convenient importing
from .commands.base import Command, CommandResult
from .commands.user_commands import CreateUserCommand, UpdateUserCommand, DeleteUserCommand
from .queries.base import Query, QueryResult, PagedQueryResult  
from .queries.user_queries import GetUserByIdQuery, GetUserByEmailQuery, GetAllUsersQuery

__all__ = [
    # Base CQRS types
    "Command",
    "CommandResult", 
    "Query",
    "QueryResult",
    "PagedQueryResult",
    # User commands
    "CreateUserCommand",
    "UpdateUserCommand", 
    "DeleteUserCommand",
    # User queries
    "GetUserByIdQuery",
    "GetUserByEmailQuery",
    "GetAllUsersQuery",
]
