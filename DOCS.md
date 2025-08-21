# API Documentation

## Architecture Overview

This microservice follows a **Hexagonal Architecture** (also known as Ports and Adapters) pattern combined with **Domain-Driven Design (DDD)** and **Command Query Responsibility Segregation (CQRS)**.

### Layer Structure

```
┌─────────────────────────────────────────────────────────────┐
│                    Interface Layer                          │
│  ┌─────────────────┐  ┌─────────────────┐  ┌──────────────┐ │
│  │   FastAPI       │  │      CLI        │  │   GraphQL    │ │
│  │  Controllers    │  │   Interface     │  │  Interface   │ │
│  └─────────────────┘  └─────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
                               │
┌─────────────────────────────────────────────────────────────┐
│                 Application Layer                           │
│  ┌─────────────────┐  ┌─────────────────┐  ┌──────────────┐ │
│  │    Commands     │  │     Queries     │  │   Handlers   │ │
│  │   (Write Side)  │  │   (Read Side)   │  │   (CQRS)     │ │
│  └─────────────────┘  └─────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
                               │
┌─────────────────────────────────────────────────────────────┐
│                   Domain Layer                              │
│  ┌─────────────────┐  ┌─────────────────┐  ┌──────────────┐ │
│  │    Entities     │  │ Value Objects   │  │   Services   │ │
│  │  (Aggregates)   │  │  (Immutable)    │  │ (Bus. Logic) │ │
│  └─────────────────┘  └─────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
                               │
┌─────────────────────────────────────────────────────────────┐
│               Infrastructure Layer                          │
│  ┌─────────────────┐  ┌─────────────────┐  ┌──────────────┐ │
│  │    MongoDB      │  │   HTTP Client   │  │    Config    │ │
│  │  Repository     │  │   (External)    │  │   Settings   │ │
│  └─────────────────┘  └─────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## API Endpoints

### User Management

#### Create User (Command)
```http
POST /api/users
Content-Type: application/json

{
    "name": "John Doe",
    "email": "john.doe@example.com"
}
```

**Response (201 Created):**
```json
{
    "success": true,
    "message": "User created successfully",
    "data": {
        "user_id": "550e8400-e29b-41d4-a716-446655440000"
    }
}
```

**Error Response (400 Bad Request):**
```json
{
    "detail": "Email john.doe@example.com is already taken"
}
```

#### Get User by ID (Query)
```http
GET /api/users/550e8400-e29b-41d4-a716-446655440000
```

**Response (200 OK):**
```json
{
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "John Doe",
    "email": "john.doe@example.com",
    "created_at": "2023-12-01T10:30:00.000Z",
    "updated_at": "2023-12-01T10:30:00.000Z",
    "version": 1
}
```

#### Get All Users (Query)
```http
GET /api/users?limit=10&offset=0
```

**Response (200 OK):**
```json
{
    "users": [
        {
            "id": "550e8400-e29b-41d4-a716-446655440000",
            "name": "John Doe",
            "email": "john.doe@example.com",
            "created_at": "2023-12-01T10:30:00.000Z",
            "updated_at": "2023-12-01T10:30:00.000Z",
            "version": 1
        }
    ],
    "total": 1,
    "page": 1,
    "page_size": 10,
    "total_pages": 1
}
```

#### Update User (Command)
```http
PUT /api/users/550e8400-e29b-41d4-a716-446655440000
Content-Type: application/json

{
    "name": "Jane Doe",
    "email": "jane.doe@example.com"
}
```

**Response (200 OK):**
```json
{
    "success": true,
    "message": "User updated successfully",
    "data": {
        "user_id": "550e8400-e29b-41d4-a716-446655440000"
    }
}
```

#### Delete User (Command)
```http
DELETE /api/users/550e8400-e29b-41d4-a716-446655440000
```

**Response (200 OK):**
```json
{
    "success": true,
    "message": "User deleted successfully"
}
```

### Health Check
```http
GET /health
```

**Response (200 OK):**
```json
{
    "status": "healthy",
    "service": "python-microservice-archetype"
}
```

## CQRS Pattern Examples

### Command Side (Write Operations)

Commands represent intent to change the system state:

```python
# Create User Command
class CreateUserCommand(Command):
    def __init__(self, name: str, email: str):
        super().__init__()
        self.name = name
        self.email = email

# Command Handler
class CreateUserCommandHandler(CommandHandler):
    async def handle(self, command: CreateUserCommand) -> CommandResult:
        # Validate business rules
        await self._user_domain_service.validate_user_creation(
            command.name, command.email
        )
        
        # Create user aggregate
        user = User.create(command.name, command.email)
        
        # Save to repository
        await self._user_repository.save(user)
        
        return CommandResult(success=True, message="User created")
```

### Query Side (Read Operations)

Queries represent requests for data without side effects:

```python
# Get User Query
class GetUserByIdQuery(Query):
    def __init__(self, user_id: UUID):
        super().__init__()
        self.user_id = user_id

# Query Handler
class GetUserByIdQueryHandler(QueryHandler):
    async def handle(self, query: GetUserByIdQuery) -> QueryResult:
        user = await self._user_repository.get_by_id(query.user_id)
        
        if user:
            return QueryResult(success=True, data=user.to_dict())
        else:
            return QueryResult(success=False, message="User not found")
```

## Domain Events

The system uses domain events to communicate changes within the domain:

```python
# Domain Event
class UserCreatedEvent(DomainEvent):
    def __init__(self, user_id: UUID, name: str, email: str):
        super().__init__(
            event_type="UserCreated",
            aggregate_id=user_id,
            version=1,
            data={"name": name, "email": email}
        )

# Usage in Entity
class User(Entity):
    @classmethod
    def create(cls, name: str, email: str) -> "User":
        user = cls(name=name, email=email)
        user.add_domain_event(UserCreatedEvent(user.id, name, email))
        return user
```

## MongoDB Integration

### Database Schema

```javascript
// users collection
{
    "_id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "John Doe",
    "email": "john.doe@example.com",
    "created_at": ISODate("2023-12-01T10:30:00.000Z"),
    "updated_at": ISODate("2023-12-01T10:30:00.000Z"),
    "version": 1
}
```

### Repository Implementation

```python
class MongoUserRepository(UserRepository):
    async def save(self, user: User) -> None:
        user_doc = {
            "_id": str(user.id),
            "name": user.name,
            "email": user.email,
            "created_at": user.created_at,
            "updated_at": user.updated_at,
            "version": user.version,
        }
        
        await self._collection.replace_one(
            {"_id": str(user.id)},
            user_doc,
            upsert=True
        )
        
        user.mark_events_as_committed()
```

## Dependency Injection

The application uses dependency injection for loose coupling:

```python
class Container(containers.DeclarativeContainer):
    # Configuration
    config = providers.Singleton(get_settings)
    
    # Database
    mongodb_connection = providers.Singleton(MongoDBConnection)
    
    # Repositories
    user_repository = providers.Factory(
        MongoUserRepository,
        database=mongodb_connection.provided.database,
    )
    
    # Command Handlers
    create_user_command_handler = providers.Factory(
        CreateUserCommandHandler,
        user_repository=user_repository,
        user_domain_service=user_domain_service,
    )
```

## Running the Application

### Development
```bash
# Start the application
uv run uvicorn src.interfaces.web.main:app --reload --host 0.0.0.0 --port 8000

# Run tests
uv run pytest

# Format code
uv run black src tests

# Check types
uv run mypy src
```

### Production
```bash
# Install production dependencies only
uv sync --no-dev

# Run with gunicorn
uv run gunicorn src.interfaces.web.main:app -w 4 -k uvicorn.workers.UnicornWorker
```

## Testing Examples

### Unit Test
```python
def test_create_user():
    # Arrange
    name = "John Doe"
    email = "john.doe@example.com"
    
    # Act
    user = User.create(name, email)
    
    # Assert
    assert user.name == name
    assert user.email == email
    assert len(user.get_uncommitted_events()) == 1
```

### Integration Test
```python
@pytest.mark.asyncio
async def test_create_user_endpoint(client):
    # Arrange
    user_data = {
        "name": "John Doe",
        "email": "john.doe@example.com"
    }
    
    # Act
    response = await client.post("/api/users", json=user_data)
    
    # Assert
    assert response.status_code == 201
    assert response.json()["success"] is True
```
