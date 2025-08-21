#!/usr/bin/env python3
"""Test MongoDB connection."""

import asyncio
import os
import ssl
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
import certifi

# Load environment variables
load_dotenv()

async def test_connection():
    """Test MongoDB connection."""
    mongodb_url = os.getenv("MONGODB_URL")
    database_name = os.getenv("DATABASE_NAME", "microservice_db")
    
    print(f"Testing connection to: {mongodb_url}")
    print(f"Database: {database_name}")
    
    try:
        # Method 1: Basic connection
        print("\n1. Testing basic connection...")
        client = AsyncIOMotorClient(mongodb_url)
        await client.admin.command("ping")
        print("✅ Basic connection successful!")
        client.close()
        
    except Exception as e:
        print(f"❌ Basic connection failed: {e}")
        
        # Method 2: With explicit SSL settings
        try:
            print("\n2. Testing with explicit SSL settings...")
            client = AsyncIOMotorClient(
                mongodb_url,
                tls=True,
                tlsCAFile=certifi.where(),
                serverSelectionTimeoutMS=5000,
            )
            await client.admin.command("ping")
            print("✅ SSL connection successful!")
            client.close()
            
        except Exception as e2:
            print(f"❌ SSL connection failed: {e2}")
            
            # Method 3: Allow invalid certificates (for testing only)
            try:
                print("\n3. Testing with relaxed SSL (not recommended for production)...")
                client = AsyncIOMotorClient(
                    mongodb_url,
                    tls=True,
                    tlsAllowInvalidCertificates=True,
                    serverSelectionTimeoutMS=5000,
                )
                await client.admin.command("ping")
                print("✅ Relaxed SSL connection successful!")
                print("⚠️  Warning: This bypasses certificate verification!")
                client.close()
                
            except Exception as e3:
                print(f"❌ All connection methods failed: {e3}")
                return False
    
    return True

if __name__ == "__main__":
    success = asyncio.run(test_connection())
    if success:
        print("\n🎉 MongoDB connection test completed successfully!")
    else:
        print("\n💥 All MongoDB connection tests failed!")
