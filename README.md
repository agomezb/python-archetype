# Python Microservice Archetype

[![Python 3.11+](https://img.s3. **Set up environment variables**:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. **Run the application**:
```bash
# Using Makefile (recommended)
make run

# Or directly with uv
uv run uvicorn src.interfaces.web.main:app --reload
```

### Development Commands

This project includes a comprehensive Makefile for easy development:

```bash
make help          # Show all available commands
make bootstrap     # Complete setup for new developers  
make run           # Start development server
make test          # Run tests
make format        # Format code (black + isort)
make lint          # Run linting (flake8)
make type-check    # Run type checking (mypy)
make quality       # Run all code quality checks
make docker-up     # Start with Docker Compose
```

### Manual Commands

- **Run tests**: `uv run pytest`e/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-green.svg)](https://www.mongodb.com/atlas)
[![UV](https://img.shields.io/badge/UV-package%20manager-orange.svg)](https://github.com/astral-sh/uv)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> A production-ready Python microservice template implementing **Hexagonal Architecture**, **Domain-Driven Design (DDD)**, and **CQRS** patterns with **FastAPI** and **MongoDB**.

## 🚀 Features

- **🏗️ Hexagonal Architecture** - Clean separation of concerns with ports and adapters
- **📐 Domain-Driven Design (DDD)** - Rich domain models with entities, value objects, and domain services
- **⚡ CQRS Pattern** - Command Query Responsibility Segregation for scalable read/write operations
- **🔌 Dependency Injection** - IoC container using dependency-injector
- **🌐 FastAPI** - Modern, fast web framework with automatic API documentation
- **🍃 MongoDB Atlas** - Cloud-native NoSQL database with proper SSL configuration
- **📦 UV Package Manager** - Ultra-fast Python package management
- **🐳 Docker Ready** - Complete containerization with docker-compose
- **🧪 Testing Suite** - Pytest with async support and coverage reporting
- **🔍 Code Quality** - Pre-commit hooks, linting, and type checking
- **📚 Comprehensive Documentation** - API docs, architecture guides, and examples

## Architecture Overview

```
src/
├── domain/              # Core business logic (entities, value objects, domain services)
├── application/         # Use cases, commands, queries, and application services
├── infrastructure/      # External concerns (database, web framework, etc.)
└── interfaces/          # API controllers and DTOs
```

### Hexagonal Architecture Layers

1. **Domain Layer**: Contains business entities, value objects, and domain services
2. **Application Layer**: Orchestrates domain objects to fulfill use cases
3. **Infrastructure Layer**: Implements external dependencies (database, messaging, etc.)
4. **Interface Layer**: Handles external communication (REST APIs, CLI, etc.)

## 🚀 Quick Start

### Prerequisites

- **Python 3.11+**
- **UV package manager** (will be auto-installed)
- **MongoDB Atlas account** (or local MongoDB)

### Installation

1. **Install UV** (if not already installed):
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. **Clone and setup the project**:
```bash
git clone <your-repo>
cd python-microservice-archetype
uv sync --dev
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Run the application:
```bash
uv run uvicorn src.interfaces.web.main:app --reload
```

### Development

- **Run tests**: `uv run pytest`
- **Format code**: `uv run black src tests`
- **Sort imports**: `uv run isort src tests`
- **Type checking**: `uv run mypy src`
- **Linting**: `uv run flake8 src`

## Project Structure

```
python-microservice-archetype/
├── src/
│   ├── domain/
│   │   ├── entities/
│   │   ├── value_objects/
│   │   ├── repositories/
│   │   └── services/
│   ├── application/
│   │   ├── commands/
│   │   ├── queries/
│   │   ├── handlers/
│   │   └── services/
│   ├── infrastructure/
│   │   ├── database/
│   │   ├── repositories/
│   │   └── config/
│   └── interfaces/
│       └── web/
├── tests/
├── pyproject.toml
└── README.md
```

## Example Usage

### Creating a User (Command)
```python
POST /api/users
{
    "name": "John Doe",
    "email": "john@example.com"
}
```

### Getting Users (Query)
```python
GET /api/users?limit=10&offset=0
```

## 📚 Documentation

For detailed technical documentation including:
- **API Reference** - Complete endpoint documentation
- **Architecture Guide** - In-depth explanation of patterns and layers  
- **CQRS Examples** - Command and query implementation patterns
- **MongoDB Integration** - Database schema and repository patterns

See: [DOCS.md](DOCS.md)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## License

MIT License
