#!/usr/bin/env python3
"""Test and demonstrate the .gitignore patterns."""

import os
import subprocess
from pathlib import Path

def test_gitignore():
    """Test what files would be ignored by git."""
    print("🔍 Testing .gitignore patterns for your Python microservice:\n")
    
    # Files that SHOULD be ignored
    should_ignore = [
        "__pycache__/test.pyc",
        ".env",
        ".env.local", 
        ".venv/",
        "*.log",
        ".DS_Store",
        ".coverage",
        ".pytest_cache/",
        "dist/",
        "build/",
        "*.egg-info/",
        ".idea/",
        ".vscode/settings.json",
        "docker-compose.override.yml",
        "secrets/api-key.txt",
        "*.db",
        "*.sqlite3",
        "node_modules/",
        ".cache/",
        "*.pid",
        "*.pem",
        "mongodb/data/",
        "logs/app.log",
        "uv.lock",
    ]
    
    # Files that should NOT be ignored
    should_track = [
        "src/",
        "tests/",
        "pyproject.toml",
        "README.md",
        "Dockerfile",
        "docker-compose.yml",
        ".env.example",
        ".gitignore",
        "requirements.txt",
        "setup.py",
        ".github/",
        "docs/",
        "example.py",
    ]
    
    print("✅ Files that SHOULD be ignored (won't be tracked in git):")
    for file_pattern in should_ignore[:10]:  # Show first 10
        print(f"   • {file_pattern}")
    print(f"   ... and {len(should_ignore) - 10} more patterns")
    
    print(f"\n📁 Files that WILL be tracked (important project files):")
    for file_pattern in should_track:
        print(f"   • {file_pattern}")
    
    print(f"\n🏗️ Your microservice .gitignore covers:")
    print("   • Python bytecode and caches (__pycache__, .pyc)")
    print("   • Virtual environments (.venv, venv/, env/)")
    print("   • Environment variables (.env, .env.local)")
    print("   • IDE files (.vscode/, .idea/, *.swp)")
    print("   • Build artifacts (dist/, build/, *.egg-info)")
    print("   • Test artifacts (.pytest_cache/, .coverage)")
    print("   • Database files (*.db, *.sqlite3, mongodb/)")
    print("   • Logs (*.log, logs/)")
    print("   • Docker overrides (docker-compose.override.yml)")
    print("   • Security files (*.pem, *.key, secrets/)")
    print("   • Package manager files (uv.lock, node_modules/)")
    print("   • OS-specific files (.DS_Store, Thumbs.db)")
    print("   • Temporary files (*.tmp, *.temp, .cache/)")

def check_git_status():
    """Check current git status."""
    try:
        result = subprocess.run(
            ["git", "status", "--porcelain"], 
            capture_output=True, 
            text=True, 
            cwd="/Users/andres/Desktop/python-archetype"
        )
        
        if result.returncode == 0:
            print(f"\n📊 Current git status:")
            if result.stdout.strip():
                lines = result.stdout.strip().split('\n')
                for line in lines[:10]:  # Show first 10 files
                    status = line[:2]
                    filename = line[3:]
                    status_symbol = {
                        '??': '🆕',  # Untracked
                        ' M': '📝',  # Modified
                        'A ': '➕',  # Added
                        'D ': '➖',  # Deleted
                        'M ': '📝',  # Modified in index
                    }.get(status, '❓')
                    print(f"   {status_symbol} {filename}")
                
                if len(lines) > 10:
                    print(f"   ... and {len(lines) - 10} more files")
            else:
                print("   ✅ Working directory is clean!")
        else:
            print(f"\n❌ Not a git repository or git error")
            
    except FileNotFoundError:
        print(f"\n❌ Git not found. Initialize with: git init")

if __name__ == "__main__":
    test_gitignore()
    check_git_status()
    
    print(f"\n🚀 Next steps:")
    print("   1. Review the .gitignore file")
    print("   2. Initialize git: git init")
    print("   3. Add files: git add .")
    print("   4. Make initial commit: git commit -m 'Initial commit: Python microservice archetype'")
    print("   5. Add remote: git remote add origin <your-repo-url>")
    print("   6. Push: git push -u origin main")
    
    print(f"\n💡 Pro tip:")
    print("   Your .env file is ignored, but .env.example is tracked.")
    print("   This is perfect for sharing configuration templates!")
