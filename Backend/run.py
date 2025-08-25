#!/usr/bin/env python3
"""
Script to run the NeuroByte AI backend application.
This script sets up the environment and starts the FastAPI server.
"""

import os
import sys
import subprocess
import time
from pathlib import Path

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
    print("Starting NeuroByte AI backend...")
    
    # Import and run the FastAPI app
    try:
        from main import app
        print("Backend application initialized successfully")
        
        # For development, we can start the server
        import uvicorn
        print("Starting FastAPI server on http://127.0.0.1:8000")
        
        # Run the server
        uvicorn.run(
            "main:app",
            host="127.0.0.1",
            port=8000,
            log_level="info",
            reload=True  # Auto-reload for development
        )
        
    except ImportError as e:
        print(f"Failed to import backend application: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error running backend application: {e}")
        sys.exit(1)

def start_frontend():
    """Start the frontend server."""
    print("Starting NeuroByte AI frontend...")
    
    try:
        frontend_dir = Path(__file__).parent / "Frontend"
        server_script = frontend_dir / "server.py"
        
        if server_script.exists():
            # Change to frontend directory and run the server
            os.chdir(frontend_dir)
            subprocess.run([sys.executable, "server.py"])
        else:
            print("Frontend server script not found")
            sys.exit(1)
            
    except Exception as e:
        print(f"Error starting frontend: {e}")
        sys.exit(1)

def main():
    """Main function to run the application."""
    print("Setting up NeuroByte AI application...")
    
    # Setup environment
    setup_environment()
    
    # Start both backend and frontend
    start_backend()

if __name__ == "__main__":
    main()