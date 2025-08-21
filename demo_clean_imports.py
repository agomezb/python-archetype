#!/usr/bin/env python3
"""Example showing clean imports thanks to __init__.py files."""

print("🎯 Clean API usage thanks to __init__.py files:\n")

# Before: Deep imports required
print("❌ Without good __init__.py files, you'd need:")
print("from src.domain.entities.user import User")
print("from src.domain.value_objects.user import Email") 
print("from src.application.commands.user_commands import CreateUserCommand")
print("from src.application.handlers.user_command_handlers import CreateUserCommandHandler")

print("\n✅ With good __init__.py files, you can do:")
print("from src.domain import User, Email")
print("from src.application import CreateUserCommand")

print("\n🚀 Let's test this in action:")

# Clean imports thanks to __init__.py
try:
    from src.domain import User, Email
    from src.application import CreateUserCommand
    
    print("\n✅ Successfully imported:")
    print(f"   User: {User}")
    print(f"   Email: {Email}")
    print(f"   CreateUserCommand: {CreateUserCommand}")
    
    # Create instances to show they work
    email = Email("test@example.com")
    user = User.create("Test User", str(email))
    command = CreateUserCommand("Test User", "test@example.com")
    
    print(f"\n🧪 Created instances:")
    print(f"   Email: {email}")
    print(f"   User ID: {user.id}")
    print(f"   Command ID: {command.command_id}")
    
except ImportError as e:
    print(f"❌ Import failed: {e}")

print("\n" + "="*50)
print("🏗️ Architecture benefits with __init__.py:")
print("• Domain layer exports business objects cleanly")
print("• Application layer exports CQRS commands/queries")
print("• Infrastructure can be swapped without changing imports")
print("• Clear separation of concerns")
print("• Easy to understand package boundaries")

print("\n📦 Package structure benefits:")
print("• src.domain → Business logic (entities, value objects)")
print("• src.application → Use cases (commands, queries)")  
print("• src.infrastructure → External dependencies")
print("• src.interfaces → API controllers")

print("\n✨ This makes the codebase:")
print("• More maintainable")
print("• Easier to test") 
print("• Better documented")
print("• IDE-friendly with autocompletion")
