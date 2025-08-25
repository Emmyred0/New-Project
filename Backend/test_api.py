#!/usr/bin/env python3
"""
Simple test script to verify the NeuroByte AI backend is working.
"""

import os
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

def setup_test_environment():
    """Setup test environment variables."""
    if not os.environ.get("NEUROBYTE_PASSWORD"):
        os.environ["NEUROBYTE_PASSWORD"] = "test-password-12345"
        print("Set test NEUROBYTE_PASSWORD")
    
    if not os.environ.get("AI_NAME"):
        os.environ["AI_NAME"] = "Test NeuroByte AI"
        print("Set test AI_NAME")
    
    if not os.environ.get("ALLOWED_ORIGINS"):
        os.environ["ALLOWED_ORIGINS"] = "http://localhost:3000"
        print("Set test ALLOWED_ORIGINS")

def test_imports():
    """Test that all modules can be imported correctly."""
    try:
        from main import app
        print("+ main.py imports successfully")
        
        from ai import PersonalAI
        print("+ ai.py imports successfully")
        
        # Test basic AI initialization
        ai = PersonalAI("Test AI")
        print("+ PersonalAI can be instantiated")
        
        return True
    except Exception as e:
        print(f"- Import test failed: {e}")
        return False

def test_config():
    """Test configuration loading."""
    try:
        from main import Config
        Config.validate()
        print("+ Configuration validation passes")
        return True
    except Exception as e:
        print(f"- Configuration test failed: {e}")
        return False

def test_endpoints():
    """Test basic endpoint functionality."""
    try:
        from main import app
        from fastapi.testclient import TestClient
        
        client = TestClient(app)
        
        # Test home endpoint
        response = client.get("/")
        assert response.status_code == 200
        print("+ Home endpoint works")
        
        # Test health endpoint
        response = client.get("/health")
        assert response.status_code == 200
        print("+ Health endpoint works")
        
        return True
    except ImportError as e:
        print(f"- Endpoint test failed (missing dependency): {e}")
        print("  Install httpx to run endpoint tests: pip install httpx")
        return False
    except Exception as e:
        print(f"- Endpoint test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("Running NeuroByte AI backend tests...\n")
    
    # Setup test environment
    setup_test_environment()
    
    tests = [
        test_imports,
        test_config,
        test_endpoints
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("All tests passed! The backend is working correctly.")
        return 0
    else:
        print("Some tests failed.")
        return 1

if __name__ == "__main__":
    sys.exit(main())