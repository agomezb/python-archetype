"""Test configuration."""
import pytest
from uuid import uuid4

from src.domain.entities.user import User


@pytest.fixture
def sample_user():
    """Sample user fixture."""
    return User.create(name="John Doe", email="john.doe@example.com")


@pytest.fixture
def user_id():
    """Sample user ID fixture."""
    return uuid4()
