# GitHub Copilot Instructions

## Project Overview

This is a **Python microservice archetype** implementing **Hexagonal Architecture**, **Domain-Driven Design (DDD)**, and **CQRS** patterns with **FastAPI** and **MongoDB**. Use this context to provide accurate, architecture-compliant suggestions.

## Architecture Patterns

### Hexagonal Architecture (Ports & Adapters)
- **Domain Layer** (`src/domain/`): Pure business logic, no external dependencies
- **Application Layer** (`src/application/`): Use cases, commands, queries, handlers
- **Infrastructure Layer** (`src/infrastructure/`): External dependencies (DB, web framework)
- **Interface Layer** (`src/interfaces/`): Controllers, DTOs, dependency injection

### Domain-Driven Design (DDD)
- **Entities**: Have identity, mutable state, business rules
- **Value Objects**: Immutable, no identity, validation logic
- **Aggregates**: Consistency boundaries, root entities
- **Domain Services**: Business logic that doesn't belong to entities
- **Repository Interfaces**: In domain layer, implementations in infrastructure

### CQRS (Command Query Responsibility Segregation)
- **Commands**: Write operations, return success/failure
- **Queries**: Read operations, return data
- **Handlers**: Separate handlers for commands and queries
- **Events**: Domain events for side effects

## Technology Stack

### Core Technologies
- **Python 3.11+**: Use modern Python features (dataclasses, type hints, async/await)
- **FastAPI**: Async web framework with automatic API documentation
- **MongoDB**: NoSQL database with Motor async driver
- **UV**: Package manager (use `uv add` for dependencies)
- **Pydantic**: Data validation and settings management

### Key Libraries
- `dependency-injector`: IoC container for dependency injection
- `motor`: Async MongoDB driver
- `structlog`: Structured logging
- `pytest`: Testing framework with async support
- `black`: Code formatting
- `mypy`: Type checking

## Coding Guidelines

### General Principles
1. **Follow SOLID principles**
2. **Use dependency injection** for all external dependencies
3. **Write comprehensive type hints**
4. **Implement proper error handling**
5. **Follow async/await patterns consistently**
6. **Use domain events for side effects**

### Code Style
- **Format with Black**: `uv run black src tests`
- **Sort imports with isort**: `uv run isort src tests`
- **Use type hints**: All functions must have proper type annotations
- **Document public APIs**: Use docstrings for classes and public methods
- **Follow PEP 8**: Naming conventions and code structure

### Architecture Rules

#### Domain Layer (`src/domain/`)
```python
# ✅ DO: Pure business logic
class User:
    def __init__(self, user_id: UserId, name: str, email: Email):
        self._user_id = user_id
        self._name = name
        self._email = email
        self._events: List[DomainEvent] = []
    
    def update_email(self, new_email: Email) -> None:
        if self._email != new_email:
            self._email = new_email
            self._events.append(UserEmailUpdated(self._user_id, new_email))

# ❌ DON'T: Import infrastructure dependencies
from motor.motor_asyncio import AsyncIOMotorClient  # Wrong layer!
```

#### Application Layer (`src/application/`)
```python
# ✅ DO: Use cases and orchestration
@dataclass
class CreateUserCommand:
    name: str
    email: str

class CreateUserHandler:
    def __init__(self, user_repository: UserRepository):
        self._repository = user_repository
    
    async def handle(self, command: CreateUserCommand) -> UserCreatedResponse:
        # Orchestrate domain objects
        pass

# ✅ DO: Separate commands and queries
class GetUserQuery:
    def __init__(self, user_id: str):
        self.user_id = user_id
```

#### Infrastructure Layer (`src/infrastructure/`)
```python
# ✅ DO: Implement repository interfaces
class MongoUserRepository(UserRepository):
    def __init__(self, database: AsyncIOMotorDatabase):
        self._collection = database.users
    
    async def save(self, user: User) -> None:
        # Implementation details
        pass

# ✅ DO: Handle database connections
async def create_mongodb_client() -> AsyncIOMotorClient:
    return AsyncIOMotorClient(
        settings.MONGODB_URL,
        ssl=True,
        ssl_ca_certs=certifi.where()
    )
```

#### Interface Layer (`src/interfaces/`)
```python
# ✅ DO: Handle HTTP concerns only
@router.post("/users", response_model=UserResponse)
async def create_user(
    request: CreateUserRequest,
    handler: CreateUserHandler = Depends(Provide[Container.create_user_handler])
) -> UserResponse:
    command = CreateUserCommand(name=request.name, email=request.email)
    result = await handler.handle(command)
    return UserResponse.from_domain(result)
```

### Testing Guidelines

#### Unit Tests
```python
# ✅ DO: Test domain logic in isolation
def test_user_email_update():
    user = User.create("John", "john@example.com")
    new_email = Email("john.doe@example.com")
    
    user.update_email(new_email)
    
    assert user.email == new_email
    assert len(user.get_uncommitted_events()) == 2  # Created + Updated
```

#### Integration Tests
```python
# ✅ DO: Test with real dependencies
@pytest.mark.asyncio
async def test_create_user_integration(mongodb_container):
    # Test with real MongoDB
    repository = MongoUserRepository(mongodb_container.database)
    handler = CreateUserHandler(repository)
    
    command = CreateUserCommand("Jane", "jane@example.com")
    result = await handler.handle(command)
    
    assert result.success
```

### Error Handling

#### Domain Exceptions
```python
# ✅ DO: Use domain-specific exceptions
class DomainException(Exception):
    pass

class UserAlreadyExistsError(DomainException):
    def __init__(self, email: str):
        super().__init__(f"User with email {email} already exists")
```

#### Application Error Handling
```python
# ✅ DO: Convert domain exceptions to application responses
try:
    result = await handler.handle(command)
    return UserCreatedResponse(success=True, user_id=result.user_id)
except UserAlreadyExistsError as e:
    return UserCreatedResponse(success=False, error=str(e))
```

### Dependency Injection

#### Container Configuration
```python
# ✅ DO: Configure dependencies in container
class Container(DeclarativeContainer):
    # Configuration
    config = providers.Configuration()
    
    # Infrastructure
    mongodb_client = providers.Singleton(
        create_mongodb_client,
        connection_string=config.mongodb_url
    )
    
    # Repositories
    user_repository = providers.Factory(
        MongoUserRepository,
        database=mongodb_client.provided.get_database()
    )
    
    # Handlers
    create_user_handler = providers.Factory(
        CreateUserHandler,
        user_repository=user_repository
    )
```

## File Organization

### Directory Structure Rules
```
src/
├── domain/
│   ├── entities/          # Business entities (User, Order, etc.)
│   ├── value_objects/     # Immutable values (Email, UserId, etc.)
│   ├── repositories/      # Repository interfaces
│   ├── services/          # Domain services
│   └── events/            # Domain events
├── application/
│   ├── commands/          # Write operations
│   ├── queries/           # Read operations
│   └── handlers/          # Command/Query handlers
├── infrastructure/
│   ├── database/          # Database connections
│   ├── repositories/      # Repository implementations
│   └── config/            # Configuration
└── interfaces/
    ├── web/               # FastAPI controllers
    ├── dtos/              # Data Transfer Objects
    └── containers.py      # DI container
```

### Naming Conventions
- **Commands**: `CreateUserCommand`, `UpdateUserCommand`
- **Queries**: `GetUserQuery`, `GetAllUsersQuery`
- **Handlers**: `CreateUserHandler`, `GetUserQueryHandler`
- **DTOs**: `CreateUserRequest`, `UserResponse`
- **Entities**: `User`, `Order` (business concepts)
- **Value Objects**: `Email`, `UserId`, `Money`

## Common Patterns

### Domain Events
```python
# ✅ DO: Publish domain events
@dataclass
class UserCreatedEvent(DomainEvent):
    user_id: UserId
    email: Email
    occurred_at: datetime = field(default_factory=datetime.utcnow)

# In entity
def create_user(name: str, email: str) -> User:
    user = User(UserId.generate(), name, Email(email))
    user._events.append(UserCreatedEvent(user.id, user.email))
    return user
```

### Repository Pattern
```python
# ✅ DO: Define interfaces in domain
class UserRepository(ABC):
    @abstractmethod
    async def save(self, user: User) -> None:
        pass
    
    @abstractmethod
    async def get_by_id(self, user_id: UserId) -> Optional[User]:
        pass
    
    @abstractmethod
    async def get_by_email(self, email: Email) -> Optional[User]:
        pass
```

### Value Objects
```python
# ✅ DO: Use value objects for validation
@dataclass(frozen=True)
class Email:
    value: str
    
    def __post_init__(self):
        if not self._is_valid_email(self.value):
            raise ValueError(f"Invalid email: {self.value}")
    
    def _is_valid_email(self, email: str) -> bool:
        return "@" in email and "." in email
```

## Environment Configuration

### Settings Pattern
```python
# ✅ DO: Use Pydantic for settings
class Settings(BaseSettings):
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "microservice_db"
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
```

## Performance Considerations

- **Use async/await** for all I/O operations
- **Batch database operations** when possible
- **Implement proper connection pooling** for MongoDB
- **Use indexes** for frequently queried fields
- **Consider caching** for read-heavy operations

## Security Guidelines

- **Validate all inputs** using Pydantic models
- **Use environment variables** for secrets
- **Implement proper SSL/TLS** for database connections
- **Log security events** appropriately
- **Don't log sensitive data** (passwords, tokens)

## When to Suggest What

### For Domain Layer
- Suggest entity methods for business logic
- Recommend value objects for validation
- Propose domain services for complex business rules
- Add domain events for side effects

### For Application Layer
- Create command/query objects for use cases
- Implement handlers for orchestration
- Add validation and error handling
- Use dependency injection

### For Infrastructure Layer
- Implement repository patterns
- Handle database connections
- Manage external service integrations
- Configure logging and monitoring

### For Interface Layer
- Create REST endpoints with proper HTTP status codes
- Implement request/response DTOs
- Add input validation
- Handle authentication/authorization

Remember: **Always follow the dependency rule** - dependencies point inward toward the domain layer. Never import from outer layers in inner layers.
