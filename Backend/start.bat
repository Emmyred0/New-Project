@echo off

REM Script to install dependencies and start the NeuroByte AI backend

echo NeuroByte AI Setup
echo ==================

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed. Please install Python and try again.
    pause
    exit /b 1
)

REM Check if pip is installed
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo pip is not installed. Please install pip and try again.
    pause
    exit /b 1
)

echo Installing dependencies...
pip install -r requirements.txt

REM Set default environment variables if not already set
if "%NEUROBYTE_PASSWORD%"=="" (
    set NEUROBYTE_PASSWORD=secret-key-12345
    echo Set default NEUROBYTE_PASSWORD to 'secret-key-12345'
)

if "%AI_NAME%"=="" (
    set AI_NAME=NeuroByte AI
    echo Set default AI_NAME to 'NeuroByte AI'
)

if "%ALLOWED_ORIGINS%"=="" (
    set ALLOWED_ORIGINS=http://localhost:3000
    echo Set default ALLOWED_ORIGINS to 'http://localhost:3000'
)

echo.
echo Choose an option:
echo 1. Start backend only
echo 2. Start both backend and frontend
echo.
set /p choice="Enter your choice (1 or 2): "

if "%choice%"=="2" (
    echo Starting NeuroByte AI backend and frontend...
    echo Backend API: http://127.0.0.1:8000
    echo Frontend UI: http://localhost:3000
    echo API Documentation: http://127.0.0.1:8000/docs
    echo Press Ctrl+C to stop both servers
    python start_all.py
) else (
    echo Starting NeuroByte AI backend...
    echo Access the API at http://127.0.0.1:8000
    echo API Documentation: http://127.0.0.1:8000/docs
    echo Press Ctrl+C to stop the server
    python run.py
)

pause