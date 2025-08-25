#!/usr/bin/env python3
"""
Simple HTTP server to serve the NeuroByte AI frontend.
"""

import http.server
import socketserver
import os
from pathlib import Path

# Set the port for the frontend server
PORT = 3000

# Set the directory to serve files from
FRONTEND_DIR = Path(__file__).parent

class FrontendHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND_DIR), **kwargs)
    
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, X-API-Key')
        super().end_headers()

def main():
    """Start the frontend server."""
    os.chdir(FRONTEND_DIR)
    
    with socketserver.TCPServer(("", PORT), FrontendHandler) as httpd:
        print(f"NeuroByte AI Frontend Server started at http://localhost:{PORT}")
        print(f"Serving files from: {FRONTEND_DIR}")
        print("Press Ctrl+C to stop the server")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
            httpd.server_close()

if __name__ == "__main__":
    main()