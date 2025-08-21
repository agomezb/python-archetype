.PHONY: help install install-dev clean test test-cov lint format type-check run run-prod docker-build docker-up docker-down logs setup-env

# Default target
help: ## Show this help message
	@echo "Python Microservice Archetype - Available Commands:"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Installation
install: ## Install production dependencies
	uv sync --no-dev

install-dev: ## Install development dependencies
	uv sync --dev

# Environment setup
setup-env: ## Copy .env.example to .env if it doesn't exist
	@if [ ! -f .env ]; then \
		cp .env.example .env; \
		echo "Created .env file from .env.example"; \
		echo "Please edit .env with your configuration"; \
	else \
		echo ".env file already exists"; \
	fi

# Cleaning
clean: ## Clean up cache and temporary files
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -name ".coverage" -delete

# Testing
test: ## Run tests
	uv run pytest

test-cov: ## Run tests with coverage report
	uv run pytest --cov=src --cov-report=html --cov-report=term-missing

test-watch: ## Run tests in watch mode
	uv run pytest-watch

# Code Quality
lint: ## Run linting (flake8)
	uv run flake8 src tests

format: ## Format code with black and isort
	uv run black src tests
	uv run isort src tests

format-check: ## Check if code is properly formatted
	uv run black --check src tests
	uv run isort --check-only src tests

type-check: ## Run type checking with mypy
	uv run mypy src

quality: format lint type-check ## Run all code quality checks

# Development
run: ## Run development server with auto-reload
	uv run uvicorn src.interfaces.web.main:app --reload --host 0.0.0.0 --port 8000

run-prod: ## Run production server with gunicorn
	uv run gunicorn src.interfaces.web.main:app -w 4 -k uvicorn.workers.UnicornWorker --bind 0.0.0.0:8000

dev: setup-env install-dev ## Setup development environment
	@echo "Development environment ready!"
	@echo "Run 'make run' to start the development server"

# Docker
docker-build: ## Build Docker image
	docker build -t python-microservice-archetype .

docker-up: ## Start services with docker-compose
	docker-compose up -d

docker-down: ## Stop services with docker-compose
	docker-compose down

docker-logs: ## Show docker-compose logs
	docker-compose logs -f

docker-clean: ## Clean up Docker containers and images
	docker-compose down -v
	docker system prune -f

# Database
db-shell: ## Connect to MongoDB shell (requires running MongoDB)
	mongosh $(shell grep MONGODB_URL .env 2>/dev/null | cut -d'=' -f2 || echo "mongodb://localhost:27017")/$(shell grep DATABASE_NAME .env 2>/dev/null | cut -d'=' -f2 || echo "microservice_db")

# Utilities
logs: ## Show application logs (if running in background)
	tail -f logs/app.log 2>/dev/null || echo "No log file found"

check-deps: ## Check for outdated dependencies
	uv pip list --outdated

security: ## Run security checks
	uv run bandit -r src/

# CI/CD
ci: install-dev format-check lint type-check test ## Run CI pipeline locally

pre-commit: format lint type-check test ## Run pre-commit checks

# Production deployment preparation
build: clean install test ## Prepare for production build
	@echo "Production build ready"

# Project setup for new developers
bootstrap: setup-env install-dev ## Bootstrap project for new developers
	@echo ""
	@echo "🎉 Project setup complete!"
	@echo ""
	@echo "Next steps:"
	@echo "1. Edit .env with your configuration"
	@echo "2. Start MongoDB (locally or update MONGODB_URL in .env)"
	@echo "3. Run 'make run' to start the development server"
	@echo "4. Visit http://localhost:8000/docs for API documentation"
	@echo ""

# Health checks
health: ## Check if all tools are available
	@echo "Checking development tools..."
	@which uv > /dev/null || (echo "❌ UV not found. Install with: curl -LsSf https://astral.sh/uv/install.sh | sh" && exit 1)
	@which docker > /dev/null || echo "⚠️  Docker not found (optional for local development)"
	@which mongosh > /dev/null || echo "⚠️  MongoDB shell not found (optional)"
	@echo "✅ Essential tools are available"
