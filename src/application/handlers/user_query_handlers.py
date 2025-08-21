"""User query handlers."""
import structlog

from ...domain.repositories.user_repository import UserRepository
from ..queries.base import PagedQueryResult, QueryResult
from ..queries.user_queries import GetAllUsersQuery, GetUserByEmailQuery, GetUserByIdQuery
from .base import QueryHandler

logger = structlog.get_logger()


class GetUserByIdQueryHandler(QueryHandler):
    """Get user by ID query handler."""
    
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository
    
    async def handle(self, query: GetUserByIdQuery) -> QueryResult:
        """Handle get user by ID query."""
        try:
            user = await self._user_repository.get_by_id(query.user_id)
            
            if user:
                return QueryResult(
                    success=True,
                    data=user.to_dict(),
                )
            else:
                return QueryResult(
                    success=False,
                    message="User not found",
                )
        
        except Exception as e:
            logger.error("Error getting user by ID", error=str(e))
            return QueryResult(
                success=False,
                message="An unexpected error occurred",
            )


class GetUserByEmailQueryHandler(QueryHandler):
    """Get user by email query handler."""
    
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository
    
    async def handle(self, query: GetUserByEmailQuery) -> QueryResult:
        """Handle get user by email query."""
        try:
            user = await self._user_repository.get_by_email(query.email)
            
            if user:
                return QueryResult(
                    success=True,
                    data=user.to_dict(),
                )
            else:
                return QueryResult(
                    success=False,
                    message="User not found",
                )
        
        except Exception as e:
            logger.error("Error getting user by email", error=str(e))
            return QueryResult(
                success=False,
                message="An unexpected error occurred",
            )


class GetAllUsersQueryHandler(QueryHandler):
    """Get all users query handler."""
    
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository
    
    async def handle(self, query: GetAllUsersQuery) -> PagedQueryResult:
        """Handle get all users query."""
        try:
            users = await self._user_repository.get_all(query.limit, query.offset)
            
            # For simplicity, we're not implementing total count here
            # In a real application, you might want to add a count method
            users_data = [user.to_dict() for user in users]
            
            return PagedQueryResult(
                success=True,
                data=users_data,
                total=len(users_data),  # This is not accurate for pagination
                page=query.offset // query.limit + 1,
                page_size=query.limit,
            )
        
        except Exception as e:
            logger.error("Error getting all users", error=str(e))
            return PagedQueryResult(
                success=False,
                data=[],
                total=0,
                page=1,
                page_size=query.limit,
                message="An unexpected error occurred",
            )
