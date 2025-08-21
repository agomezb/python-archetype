"""Test user entity."""
import pytest
from uuid import uuid4

from src.domain.entities.user import User, UserCreatedEvent


class TestUser:
    """Test user entity."""
    
    def test_create_user(self):
        """Test user creation."""
        # Arrange
        name = "John Doe"
        email = "john.doe@example.com"
        
        # Act
        user = User.create(name, email)
        
        # Assert
        assert user.name == name
        assert user.email == email
        assert user.version == 1
        assert len(user.get_uncommitted_events()) == 1
        
        event = user.get_uncommitted_events()[0]
        assert isinstance(event, UserCreatedEvent)
        assert event.aggregate_id == user.id
    
    def test_update_user(self):
        """Test user update."""
        # Arrange
        user = User.create("John Doe", "john.doe@example.com")
        user.mark_events_as_committed()  # Clear creation event
        
        new_name = "Jane Doe"
        new_email = "jane.doe@example.com"
        
        # Act
        user.update(new_name, new_email)
        
        # Assert
        assert user.name == new_name
        assert user.email == new_email
        assert user.version == 2
        assert len(user.get_uncommitted_events()) == 1
    
    def test_user_equality(self):
        """Test user equality based on ID."""
        # Arrange
        user_id = uuid4()
        user1 = User(user_id, "John Doe", "john@example.com")
        user2 = User(user_id, "Jane Doe", "jane@example.com")
        user3 = User(uuid4(), "John Doe", "john@example.com")
        
        # Assert
        assert user1 == user2  # Same ID
        assert user1 != user3  # Different ID
    
    def test_user_to_dict(self):
        """Test user to dictionary conversion."""
        # Arrange
        user = User.create("John Doe", "john.doe@example.com")
        
        # Act
        user_dict = user.to_dict()
        
        # Assert
        assert "id" in user_dict
        assert "name" in user_dict
        assert "email" in user_dict
        assert "created_at" in user_dict
        assert "updated_at" in user_dict
        assert "version" in user_dict
        assert user_dict["name"] == "John Doe"
        assert user_dict["email"] == "john.doe@example.com"
