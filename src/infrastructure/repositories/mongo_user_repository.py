"""MongoDB user repository implementation."""
from datetime import datetime
from typing import List, Optional
from uuid import UUID

import structlog
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo.errors import DuplicateKeyError

from ...domain.entities.user import User
from ...domain.repositories.user_repository import UserRepository

logger = structlog.get_logger()


class MongoUserRepository(UserRepository):
    """MongoDB implementation of user repository."""
    
    def __init__(self, database: AsyncIOMotorDatabase) -> None:
        self._database = database
        self._collection = database.users
    
    async def save(self, user: User) -> None:
        """Save a user."""
        try:
            user_doc = {
                "_id": str(user.id),
                "name": user.name,
                "email": user.email,
                "created_at": user.created_at,
                "updated_at": user.updated_at,
                "version": user.version,
            }
            
            # Upsert the document
            await self._collection.replace_one(
                {"_id": str(user.id)},
                user_doc,
                upsert=True
            )
            
            # Mark domain events as committed
            user.mark_events_as_committed()
            
            logger.debug("User saved", user_id=str(user.id))
        
        except DuplicateKeyError:
            logger.warning("Duplicate user email", email=user.email)
            raise ValueError(f"User with email {user.email} already exists")
        
        except Exception as e:
            logger.error("Error saving user", error=str(e), user_id=str(user.id))
            raise
    
    async def get_by_id(self, user_id: UUID) -> Optional[User]:
        """Get user by ID."""
        try:
            user_doc = await self._collection.find_one({"_id": str(user_id)})
            
            if user_doc:
                return self._document_to_user(user_doc)
            
            return None
        
        except Exception as e:
            logger.error("Error getting user by ID", error=str(e), user_id=str(user_id))
            raise
    
    async def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        try:
            user_doc = await self._collection.find_one({"email": email})
            
            if user_doc:
                return self._document_to_user(user_doc)
            
            return None
        
        except Exception as e:
            logger.error("Error getting user by email", error=str(e), email=email)
            raise
    
    async def get_all(self, limit: int = 100, offset: int = 0) -> List[User]:
        """Get all users with pagination."""
        try:
            cursor = self._collection.find().skip(offset).limit(limit)
            user_docs = await cursor.to_list(length=limit)
            
            return [self._document_to_user(doc) for doc in user_docs]
        
        except Exception as e:
            logger.error("Error getting all users", error=str(e))
            raise
    
    async def delete(self, user_id: UUID) -> bool:
        """Delete a user."""
        try:
            result = await self._collection.delete_one({"_id": str(user_id)})
            
            if result.deleted_count > 0:
                logger.debug("User deleted", user_id=str(user_id))
                return True
            
            return False
        
        except Exception as e:
            logger.error("Error deleting user", error=str(e), user_id=str(user_id))
            raise
    
    async def exists_by_email(self, email: str) -> bool:
        """Check if user exists by email."""
        try:
            count = await self._collection.count_documents({"email": email})
            return count > 0
        
        except Exception as e:
            logger.error("Error checking user existence", error=str(e), email=email)
            raise
    
    def _document_to_user(self, doc: dict) -> User:
        """Convert MongoDB document to User entity."""
        return User(
            user_id=UUID(doc["_id"]),
            name=doc["name"],
            email=doc["email"],
            created_at=doc.get("created_at"),
            updated_at=doc.get("updated_at"),
        )
