"""Dependency injection container."""
from dependency_injector import containers, providers

from ..application.handlers.user_command_handlers import (
    CreateUserCommandHandler,
    DeleteUserCommandHandler,
    UpdateUserCommandHandler,
)
from ..application.handlers.user_query_handlers import (
    GetAllUsersQueryHandler,
    GetUserByEmailQueryHandler,
    GetUserByIdQueryHandler,
)
from ..domain.services.user_service import UserDomainService
from ..infrastructure.config.settings import Settings, get_settings
from ..infrastructure.database.connection import MongoDBConnection
from ..infrastructure.repositories.mongo_user_repository import MongoUserRepository


class Container(containers.DeclarativeContainer):
    """Dependency injection container."""
    
    # Configuration
    config = providers.Singleton(get_settings)
    
    # Database
    mongodb_connection = providers.Singleton(MongoDBConnection)
    
    # Repositories
    user_repository = providers.Factory(
        MongoUserRepository,
        database=mongodb_connection.provided.database,
    )
    
    # Domain Services
    user_domain_service = providers.Factory(
        UserDomainService,
        user_repository=user_repository,
    )
    
    # Command Handlers
    create_user_command_handler = providers.Factory(
        CreateUserCommandHandler,
        user_repository=user_repository,
        user_domain_service=user_domain_service,
    )
    
    update_user_command_handler = providers.Factory(
        UpdateUserCommandHandler,
        user_repository=user_repository,
        user_domain_service=user_domain_service,
    )
    
    delete_user_command_handler = providers.Factory(
        DeleteUserCommandHandler,
        user_repository=user_repository,
    )
    
    # Query Handlers
    get_user_by_id_query_handler = providers.Factory(
        GetUserByIdQueryHandler,
        user_repository=user_repository,
    )
    
    get_user_by_email_query_handler = providers.Factory(
        GetUserByEmailQueryHandler,
        user_repository=user_repository,
    )
    
    get_all_users_query_handler = providers.Factory(
        GetAllUsersQueryHandler,
        user_repository=user_repository,
    )
