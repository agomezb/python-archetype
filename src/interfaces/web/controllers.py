"""User API controller."""
from uuid import UUID

import structlog
from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, HTTPException, Query, status

from ...application.commands.user_commands import CreateUserCommand, DeleteUserCommand, UpdateUserCommand
from ...application.handlers.user_command_handlers import (
    CreateUserCommandHandler,
    DeleteUserCommandHandler,
    UpdateUserCommandHandler,
)
from ...application.handlers.user_query_handlers import (
    GetAllUsersQueryHandler,
    GetUserByIdQueryHandler,
)
from ...application.queries.user_queries import GetAllUsersQuery, GetUserByIdQuery
from ..containers import Container
from .dtos import (
    CreateUserRequest,
    ErrorResponse,
    SuccessResponse,
    UpdateUserRequest,
    UserResponse,
    UsersListResponse,
)

logger = structlog.get_logger()
router = APIRouter(prefix="/api/users", tags=["users"])


@router.post(
    "",
    response_model=SuccessResponse,
    status_code=status.HTTP_201_CREATED,
    responses={400: {"model": ErrorResponse}},
)
@inject
async def create_user(
    request: CreateUserRequest,
    handler: CreateUserCommandHandler = Depends(Provide[Container.create_user_command_handler]),
) -> SuccessResponse:
    """Create a new user."""
    try:
        command = CreateUserCommand(name=request.name, email=request.email)
        result = await handler.handle(command)
        
        if result.success:
            return SuccessResponse(
                message=result.message,
                data=result.data,
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result.message,
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error creating user", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    responses={404: {"model": ErrorResponse}},
)
@inject
async def get_user(
    user_id: UUID,
    handler: GetUserByIdQueryHandler = Depends(Provide[Container.get_user_by_id_query_handler]),
) -> UserResponse:
    """Get user by ID."""
    try:
        query = GetUserByIdQuery(user_id=user_id)
        result = await handler.handle(query)
        
        if result.success and result.data:
            return UserResponse(**result.data)
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error getting user", error=str(e), user_id=str(user_id))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )


@router.get(
    "",
    response_model=UsersListResponse,
)
@inject
async def get_users(
    limit: int = Query(default=100, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
    handler: GetAllUsersQueryHandler = Depends(Provide[Container.get_all_users_query_handler]),
) -> UsersListResponse:
    """Get all users with pagination."""
    try:
        query = GetAllUsersQuery(limit=limit, offset=offset)
        result = await handler.handle(query)
        
        if result.success:
            users = [UserResponse(**user_data) for user_data in result.data]
            return UsersListResponse(
                users=users,
                total=result.total,
                page=result.page,
                page_size=result.page_size,
                total_pages=result.total_pages,
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=result.message,
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error getting users", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )


@router.put(
    "/{user_id}",
    response_model=SuccessResponse,
    responses={400: {"model": ErrorResponse}, 404: {"model": ErrorResponse}},
)
@inject
async def update_user(
    user_id: UUID,
    request: UpdateUserRequest,
    handler: UpdateUserCommandHandler = Depends(Provide[Container.update_user_command_handler]),
) -> SuccessResponse:
    """Update user."""
    try:
        command = UpdateUserCommand(
            user_id=user_id,
            name=request.name,
            email=request.email,
        )
        result = await handler.handle(command)
        
        if result.success:
            return SuccessResponse(
                message=result.message,
                data=result.data,
            )
        else:
            status_code = (
                status.HTTP_404_NOT_FOUND
                if "not found" in result.message.lower()
                else status.HTTP_400_BAD_REQUEST
            )
            raise HTTPException(
                status_code=status_code,
                detail=result.message,
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error updating user", error=str(e), user_id=str(user_id))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )


@router.delete(
    "/{user_id}",
    response_model=SuccessResponse,
    responses={404: {"model": ErrorResponse}},
)
@inject
async def delete_user(
    user_id: UUID,
    handler: DeleteUserCommandHandler = Depends(Provide[Container.delete_user_command_handler]),
) -> SuccessResponse:
    """Delete user."""
    try:
        command = DeleteUserCommand(user_id=user_id)
        result = await handler.handle(command)
        
        if result.success:
            return SuccessResponse(message=result.message)
        else:
            status_code = (
                status.HTTP_404_NOT_FOUND
                if "not found" in result.message.lower()
                else status.HTTP_400_BAD_REQUEST
            )
            raise HTTPException(
                status_code=status_code,
                detail=result.message,
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error deleting user", error=str(e), user_id=str(user_id))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )
