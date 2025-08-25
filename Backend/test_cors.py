#!/usr/bin/env python3
"""
Test script to verify CORS is working correctly with the chat endpoint.
"""

import requests
import os

def test_cors_preflight():
    """Test CORS preflight request to chat endpoint."""
    url = "http://127.0.0.1:8000/chat"
    
    # Set up headers for CORS preflight
    headers = {
        "Origin": "http://localhost:3000",
        "Access-Control-Request-Method": "POST",
        "Access-Control-Request-Headers": "X-API-Key, Content-Type",
    }
    
    try:
        # Send OPTIONS request (CORS preflight)
        response = requests.options(url, headers=headers)
        print(f"OPTIONS request status code: {response.status_code}")
        print(f"OPTIONS request headers: {response.headers}")
        
        if response.status_code == 200:
            print("PASS: CORS preflight request successful")
            return True
        else:
            print(f"FAIL: CORS preflight request failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"ERROR: Error during CORS preflight test: {e}")
        return False

def test_chat_request():
    """Test actual chat request with API key."""
    url = "http://127.0.0.1:8000/chat"
    
    # Use the default password from the environment setup
    api_key = os.environ.get("NEUROBYTE_PASSWORD", "secret-key-12345")
    
    headers = {
        "X-API-Key": api_key,
        "Content-Type": "application/json",
    }
    
    data = {
        "text": "Hello, AI assistant!",
        "role": "user"
    }
    
    try:
        response = requests.post(url, json=data, headers=headers)
        print(f"POST request status code: {response.status_code}")
        
        if response.status_code == 200:
            print("PASS: Chat request successful")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"FAIL: Chat request failed with status {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"ERROR: Error during chat request test: {e}")
        return False

def main():
    """Run all tests."""
    print("Testing CORS and chat functionality...\n")
    
    # Test CORS preflight
    print("1. Testing CORS preflight (OPTIONS) request:")
    cors_success = test_cors_preflight()
    
    print("\n" + "="*50 + "\n")
    
    # Test actual chat request
    print("2. Testing actual chat (POST) request:")
    chat_success = test_chat_request()
    
    print("\n" + "="*50 + "\n")
    
    # Summary
    if cors_success and chat_success:
        print("PASS: All tests passed! CORS is working correctly.")
        return 0
    else:
        print("FAIL: Some tests failed.")
        return 1

if __name__ == "__main__":
    exit(main())