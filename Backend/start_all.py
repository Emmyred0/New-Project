#!/usr/bin/env python3
"""
Script to start both the NeuroByte AI backend and frontend servers.
"""

import os
import sys
import subprocess
import time
from pathlib import Path
from threading import Thread

# Add the current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

def setup_environment():
    """Setup required environment variables if not already set."""
    # Set default environment variables if they don't exist
    if not os.environ.get("NEUROBYTE_PASSWORD"):
        os.environ["NEUROBYTE_PASSWORD"] = "secret-key-12345"
        print("Set default NEUROBYTE_PASSWORD to 'secret-key-12345'")
    
    if not os.environ.get("AI_NAME"):
        os.environ["AI_NAME"] = "NeuroByte AI"
        print("Set default AI_NAME to 'NeuroByte AI'")
    
    if not os.environ.get("ALLOWED_ORIGINS"):
        os.environ["ALLOWED_ORIGINS"] = "http://localhost:3000"
        print("Set default ALLOWED_ORIGINS to 'http://localhost:3000'")

def start_backend():
    """Start the FastAPI backend server."""
    print("Starting NeuroByte AI backend on http://127.0.0.1:8000...")
    
    try:
        # Import and run the FastAPI app
        from main import app
        import uvicorn
        
        # Run the server
        uvicorn.run(
            "main:app",
            host="127.0.0.1",
            port=8000,
            log_level="info",
            reload=False  # Disable reload for subprocess
        )
        
    except Exception as e:
        print(f"Error starting backend: {e}")

def start_frontend():
    """Start the frontend server."""
    print("Starting NeuroByte AI frontend on http://localhost:3000...")
    
    try:
        frontend_dir = Path(__file__).parent / "Frontend"
        os.chdir(frontend_dir)
        
        # Start simple HTTP server
        subprocess.run([sys.executable, "-m", "http.server", "3000"])
        
    except Exception as e:
        print(f"Error starting frontend: {e}")

def main():
    """Main function to run both backend and frontend."""
    print("Setting up NeuroByte AI application...")
    print("Press Ctrl+C to stop both servers")
    
    # Setup environment
    setup_environment()
    
    # Start backend in a separate thread
    backend_thread = Thread(target=start_backend)
    backend_thread.daemon = True
    backend_thread.start()
    
    # Give backend a moment to start
    time.sleep(2)
    
    # Start frontend in main thread
    try:
        start_frontend()
    except KeyboardInterrupt:
        print("\nShutting down servers...")
        sys.exit(0)

if __name__ == "__main__":
    main()