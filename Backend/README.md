# NeuroByte AI Backend

Backend API for NeuroByte AI assistant built with FastAPI.

## Features

- RESTful API endpoints
- AI chat functionality
- API key authentication
- CORS support
- Chat history encryption
- Learned responses storage

## Requirements

- Python 3.7+
- FastAPI
- uvicorn
- Pydantic
- cryptography

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set environment variables (or use defaults):
```bash
export NEUROBYTE_PASSWORD="your-secret-password"
export AI_NAME="NeuroByte AI"
export ALLOWED_ORIGINS="http://localhost:3000"
```

## Running the Application

### Method 1: Start backend only (Linux/Mac)
```bash
chmod +x start.sh  # Make the script executable (Linux/Mac only)
./start.sh
```

### Method 2: Start backend only (Windows)
```cmd
start.bat
```

### Method 3: Start both backend and frontend
```bash
python start_all.py
```

### Method 4: Using the run script (backend only)
```bash
python run.py
```

### Method 5: Using uvicorn directly (backend only)
```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

### Method 6: Start frontend only
```bash
cd Frontend
python -m http.server 3000
```

## Accessing the Application

After starting the servers:
- Backend API: http://127.0.0.1:8000
- Frontend UI: http://localhost:3000
- API Documentation: http://127.0.0.1:8000/docs

## API Endpoints

- `GET /` - Home endpoint
- `GET /health` - Health check
- `POST /chat` - Chat with AI (requires API key)

## Environment Variables

- `NEUROBYTE_PASSWORD` - API key for authentication (required)
- `AI_NAME` - Name of the AI assistant (default: "NeuroByte AI")
- `ALLOWED_ORIGINS` - CORS allowed origins (default: "http://localhost:3000")

## Files

- `main.py` - Main FastAPI application
- `ai.py` - AI logic implementation
- `run.py` - Script to run the application
- `start.sh` - Linux/Mac startup script
- `start.bat` - Windows startup script
- `chatkey.key` - Encryption key for chat history
- `learned.json` - File to store learned responses
- `chats.enc` - Encrypted chat history file

## Security Notes

- The application uses API key authentication
- Chat history is encrypted using Fernet encryption
- CORS is configured with specific origins for security
- All sensitive data is logged with appropriate security measures

## Development

For development, use the reload flag:
```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

The application will automatically reload when code changes are detected.

## Testing

Run the test script to verify everything is working:
```bash
python test_api.py
```

## Deployment

### Using Docker (Recommended)

1. Build the Docker image:
   ```bash
   docker build -t neurobyte-ai-backend .
   ```

2. Run the container:
   ```bash
   docker run -p 8000:8000 neurobyte-ai-backend
   ```

### Manual Deployment

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set environment variables:
   ```bash
   export NEUROBYTE_PASSWORD="your-secret-password"
   export AI_NAME="NeuroByte AI"
   export ALLOWED_ORIGINS="http://localhost:3000"
   ```

3. Run the application:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```

### Deployment to Cloud Platforms

The application can be deployed to any cloud platform that supports Python applications:
- Heroku
- AWS EC2
- Google Cloud Platform
- Microsoft Azure
- DigitalOcean

For cloud deployment, ensure the following environment variables are set:
- `NEUROBYTE_PASSWORD` - API key for authentication
- `AI_NAME` - Name of the AI assistant
- `ALLOWED_ORIGINS` - CORS allowed origins (comma-separated list)

## Docker Compose

To run both the backend and frontend together using Docker Compose:

1. Build and run the services:
   ```bash
   docker-compose up --build
   ```

2. Access the application:
   - Backend API: http://localhost:8000
   - Frontend UI: http://localhost:3000
   - API Documentation: http://localhost:8000/docs

3. To stop the services:
   ```bash
   docker-compose down
   ```

## Deployment Scripts

For easier deployment, you can use the provided deployment scripts:
- `deploy.sh` - Deployment script for Linux/Mac
- `deploy.bat` - Deployment script for Windows

These scripts will automatically build and start the Docker containers for both the backend and frontend.