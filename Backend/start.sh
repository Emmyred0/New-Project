#!/bin/bash

# Script to install dependencies and start the NeuroByte AI backend

echo "NeuroByte AI Setup"
echo "=================="

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "Python 3 is not installed. Please install Python 3 and try again."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null
then
    echo "pip3 is not installed. Please install pip3 and try again."
    exit 1
fi

echo "Installing dependencies..."
pip3 install -r requirements.txt

# Set default environment variables if not already set
if [ -z "$NEUROBYTE_PASSWORD" ]; then
    export NEUROBYTE_PASSWORD="secret-key-12345"
    echo "Set default NEUROBYTE_PASSWORD to 'secret-key-12345'"
fi

if [ -z "$AI_NAME" ]; then
    export AI_NAME="NeuroByte AI"
    echo "Set default AI_NAME to 'NeuroByte AI'"
fi

if [ -z "$ALLOWED_ORIGINS" ]; then
    export ALLOWED_ORIGINS="http://localhost:3000"
    echo "Set default ALLOWED_ORIGINS to 'http://localhost:3000'"
fi

echo ""
echo "Choose an option:"
echo "1. Start backend only"
echo "2. Start both backend and frontend"
echo ""
read -p "Enter your choice (1 or 2): " choice

case $choice in
    1)
        echo "Starting NeuroByte AI backend..."
        echo "Access the API at http://127.0.0.1:8000"
        echo "API Documentation: http://127.0.0.1:8000/docs"
        echo "Press Ctrl+C to stop the server"
        python3 run.py
        ;;
    2)
        echo "Starting NeuroByte AI backend and frontend..."
        echo "Backend API: http://127.0.0.1:8000"
        echo "Frontend UI: http://localhost:3000"
        echo "API Documentation: http://127.0.0.1:8000/docs"
        echo "Press Ctrl+C to stop both servers"
        python3 start_all.py
        ;;
    *)
        echo "Invalid choice. Starting backend only..."
        echo "Starting NeuroByte AI backend..."
        echo "Access the API at http://127.0.0.1:8000"
        echo "Press Ctrl+C to stop the server"
        python3 run.py
        ;;
esac