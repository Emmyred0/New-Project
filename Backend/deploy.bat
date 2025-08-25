@echo off

REM NeuroByte AI Backend Deployment Script for Windows

echo NeuroByte AI Backend Deployment
echo ===============================

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Docker is not installed. Please install Docker and try again.
    pause
    exit /b 1
)

echo Building and starting NeuroByte AI application...

REM Build and start services
docker-compose up --build -d

echo Deployment completed successfully!
echo.
echo Access the application:
echo - Backend API: http://localhost:8000
echo - Frontend UI: http://localhost:3000
echo - API Documentation: http://localhost:8000/docs
echo.
echo To stop the application, run: docker-compose down
echo.
pause