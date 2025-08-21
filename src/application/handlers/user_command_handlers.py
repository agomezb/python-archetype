"""User command handlers."""
import structlog
from uuid import UUID

from ...domain.entities.user import User
from ...domain.repositories.user_repository import UserRepository
from ...domain.services.user_service import UserDomainService
from ..commands.base import CommandResult
from ..commands.user_commands import CreateUserCommand, DeleteUserCommand, UpdateUserCommand
from .base import CommandHandler

logger = structlog.get_logger()


class CreateUserCommandHandler(CommandHandler):
    """Create user command handler."""
    
    def __init__(
        self,
        user_repository: UserRepository,
        user_domain_service: UserDomainService,
    ) -> None:
        self._user_repository = user_repository
        self._user_domain_service = user_domain_service
    
    async def handle(self, command: CreateUserCommand) -> CommandResult:
        """Handle create user command."""
        try:
            # Validate business rules
            await self._user_domain_service.validate_user_creation(
                command.name, command.email
            )
            
            # Create user
            user = User.create(command.name, command.email)
            
            # Save user
            await self._user_repository.save(user)
            
            logger.info(
                "User created successfully",
                user_id=str(user.id),
                email=user.email,
            )
            
            return CommandResult(
                success=True,
                message="User created successfully",
                data={"user_id": str(user.id)},
            )
        
        except ValueError as e:
            logger.warning("User creation failed", error=str(e))
            return CommandResult(success=False, message=str(e))
        
        except Exception as e:
            logger.error("Unexpected error creating user", error=str(e))
            return CommandResult(
                success=False,
                message="An unexpected error occurred",
            )


class UpdateUserCommandHandler(CommandHandler):
    """Update user command handler."""
    
    def __init__(
        self,
        user_repository: UserRepository,
        user_domain_service: UserDomainService,
    ) -> None:
        self._user_repository = user_repository
        self._user_domain_service = user_domain_service
    
    async def handle(self, command: UpdateUserCommand) -> CommandResult:
        """Handle update user command."""
        try:
            # Get existing user
            user = await self._user_repository.get_by_id(command.user_id)
            if not user:
                return CommandResult(success=False, message="User not found")
            
            # Validate email uniqueness (excluding current user)
            if not await self._user_domain_service.is_email_unique(
                command.email, str(command.user_id)
            ):
                return CommandResult(
                    success=False,
                    message=f"Email {command.email} is already taken",
                )
            
            # Update user
            user.update(command.name, command.email)
            
            # Save user
            await self._user_repository.save(user)
            
            logger.info(
                "User updated successfully",
                user_id=str(user.id),
                email=user.email,
            )
            
            return CommandResult(
                success=True,
                message="User updated successfully",
                data={"user_id": str(user.id)},
            )
        
        except ValueError as e:
            logger.warning("User update failed", error=str(e))
            return CommandResult(success=False, message=str(e))
        
        except Exception as e:
            logger.error("Unexpected error updating user", error=str(e))
            return CommandResult(
                success=False,
                message="An unexpected error occurred",
            )


class DeleteUserCommandHandler(CommandHandler):
    """Delete user command handler."""
    
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository
    
    async def handle(self, command: DeleteUserCommand) -> CommandResult:
        """Handle delete user command."""
        try:
            # Check if user exists
            user = await self._user_repository.get_by_id(command.user_id)
            if not user:
                return CommandResult(success=False, message="User not found")
            
            # Delete user
            deleted = await self._user_repository.delete(command.user_id)
            
            if deleted:
                logger.info("User deleted successfully", user_id=str(command.user_id))
                return CommandResult(
                    success=True,
                    message="User deleted successfully",
                )
            else:
                return CommandResult(success=False, message="Failed to delete user")
        
        except Exception as e:
            logger.error("Unexpected error deleting user", error=str(e))
            return CommandResult(
                success=False,
                message="An unexpected error occurred",
            )
