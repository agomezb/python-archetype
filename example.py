#!/usr/bin/env python3
"""Example usage script demonstrating the microservice functionality."""

import asyncio
import json
from uuid import uuid4

import httpx


async def main():
    """Run example API calls."""
    base_url = "http://localhost:8000"
    
    async with httpx.AsyncClient(base_url=base_url) as client:
        print("🚀 Python Microservice Archetype Example")
        print("=" * 50)
        
        # Health check
        print("\n1. Health Check")
        health_response = await client.get("/health")
        print(f"Status: {health_response.status_code}")
        print(f"Response: {health_response.json()}")
        
        # Create user (Command)
        print("\n2. Create User (Command)")
        user_data = {
            "name": "Alice Johnson",
            "email": "alice.johnson@example.com"
        }
        create_response = await client.post("/api/users", json=user_data)
        print(f"Status: {create_response.status_code}")
        print(f"Response: {json.dumps(create_response.json(), indent=2)}")
        
        if create_response.status_code == 201:
            user_id = create_response.json()["data"]["user_id"]
            
            # Get user by ID (Query)
            print(f"\n3. Get User by ID (Query)")
            get_response = await client.get(f"/api/users/{user_id}")
            print(f"Status: {get_response.status_code}")
            print(f"Response: {json.dumps(get_response.json(), indent=2)}")
            
            # Update user (Command)
            print(f"\n4. Update User (Command)")
            update_data = {
                "name": "Alice Smith",
                "email": "alice.smith@example.com"
            }
            update_response = await client.put(f"/api/users/{user_id}", json=update_data)
            print(f"Status: {update_response.status_code}")
            print(f"Response: {json.dumps(update_response.json(), indent=2)}")
            
            # Get all users (Query)
            print(f"\n5. Get All Users (Query)")
            list_response = await client.get("/api/users?limit=10&offset=0")
            print(f"Status: {list_response.status_code}")
            print(f"Response: {json.dumps(list_response.json(), indent=2)}")
            
            # Delete user (Command)
            print(f"\n6. Delete User (Command)")
            delete_response = await client.delete(f"/api/users/{user_id}")
            print(f"Status: {delete_response.status_code}")
            print(f"Response: {json.dumps(delete_response.json(), indent=2)}")
        
        # Try to create duplicate email
        print("\n7. Create User with Duplicate Email (Error Case)")
        duplicate_response = await client.post("/api/users", json=user_data)
        print(f"Status: {duplicate_response.status_code}")
        if duplicate_response.status_code != 201:
            print(f"Error: {duplicate_response.json()}")
        
        print("\n✅ Example completed!")


if __name__ == "__main__":
    asyncio.run(main())
