#!/bin/bash

# Development setup script
echo "Setting up Python Microservice Archetype..."

# Check if UV is installed
if ! command -v uv &> /dev/null; then
    echo "UV is not installed. Installing UV..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    source $HOME/.cargo/env
fi

# Install dependencies
echo "Installing dependencies..."
uv sync --dev

# Copy environment file
if [ ! -f .env ]; then
    echo "Creating environment file..."
    cp .env.example .env
    echo "Please edit .env with your configuration"
fi

# Install pre-commit hooks
echo "Installing pre-commit hooks..."
uv run pre-commit install

echo "Setup complete!"
echo "Run 'uv run uvicorn src.interfaces.web.main:app --reload' to start the application"
