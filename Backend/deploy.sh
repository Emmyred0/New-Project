#!/bin/bash

# NeuroByte AI Backend Deployment Script

echo "NeuroByte AI Backend Deployment"
echo "==============================="

# Check if Docker is installed
if ! command -v docker &> /dev/null
then
    echo "Docker is not installed. Please install Docker and try again."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null
then
    echo "Docker Compose is not installed. Please install Docker Compose and try again."
    exit 1
fi

echo "Building and starting NeuroByte AI application..."

# Build and start services
docker-compose up --build -d

echo "Deployment completed successfully!"
echo ""
echo "Access the application:"
echo "- Backend API: http://localhost:8000"
echo "- Frontend UI: http://localhost:3000"
echo "- API Documentation: http://localhost:8000/docs"
echo ""
echo "To stop the application, run: docker-compose down"