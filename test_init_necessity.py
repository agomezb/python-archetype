#!/usr/bin/env python3
"""Test what happens without __init__.py files."""

import os
import tempfile
import shutil

def test_without_init_files():
    """Test package imports without __init__.py files."""
    print("🧪 Testing package behavior without __init__.py files:\n")
    
    # Create a temporary directory structure without __init__.py
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create structure without __init__.py
        test_pkg = os.path.join(temp_dir, "test_package")
        sub_pkg = os.path.join(test_pkg, "subpackage")
        os.makedirs(sub_pkg)
        
        # Create a module
        with open(os.path.join(sub_pkg, "module.py"), "w") as f:
            f.write("def hello(): return 'Hello from module!'")
        
        # Try to import (this will work in Python 3.3+)
        import sys
        sys.path.insert(0, temp_dir)
        
        try:
            from test_package.subpackage.module import hello
            print("✅ Import works WITHOUT __init__.py (implicit namespace packages)")
            print(f"   Result: {hello()}")
        except ImportError as e:
            print(f"❌ Import failed: {e}")
        
        # But try to import the package itself
        try:
            import test_package.subpackage
            print("✅ Package import works")
            print(f"   Package object: {test_package.subpackage}")
        except ImportError as e:
            print(f"❌ Package import failed: {e}")
        
        sys.path.remove(temp_dir)

def test_with_init_files():
    """Test package imports with __init__.py files.""" 
    print("\n🧪 Testing package behavior WITH __init__.py files:\n")
    
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create structure WITH __init__.py
        test_pkg = os.path.join(temp_dir, "test_package2")
        sub_pkg = os.path.join(test_pkg, "subpackage")
        os.makedirs(sub_pkg)
        
        # Create __init__.py files
        with open(os.path.join(test_pkg, "__init__.py"), "w") as f:
            f.write('"""Test package."""')
        
        with open(os.path.join(sub_pkg, "__init__.py"), "w") as f:
            f.write('"""Subpackage with exports."""\nfrom .module import hello\n__all__ = ["hello"]')
        
        # Create a module
        with open(os.path.join(sub_pkg, "module.py"), "w") as f:
            f.write("def hello(): return 'Hello from module with __init__!'")
        
        import sys
        sys.path.insert(0, temp_dir)
        
        try:
            # Now we can import directly from the subpackage!
            from test_package2.subpackage import hello
            print("✅ Direct import works WITH __init__.py")
            print(f"   Result: {hello()}")
        except ImportError as e:
            print(f"❌ Import failed: {e}")
        
        try:
            import test_package2.subpackage
            print("✅ Package import works")
            print(f"   Available: {getattr(test_package2.subpackage, '__all__', [])}")
        except ImportError as e:
            print(f"❌ Package import failed: {e}")
        
        sys.path.remove(temp_dir)

if __name__ == "__main__":
    test_without_init_files()
    test_with_init_files()
    
    print("\n" + "="*60)
    print("📋 SUMMARY:")
    print("• __init__.py files are NOT required in Python 3.3+")
    print("• BUT they provide important benefits:")
    print("  - Explicit package declaration")
    print("  - Package initialization code")
    print("  - Clean API exports (__all__)")
    print("  - Better tooling support")
    print("  - Documentation and discoverability")
    print("\n✅ For production microservices: KEEP __init__.py files!")
    print("❌ Only skip them for simple scripts or namespace packages")
