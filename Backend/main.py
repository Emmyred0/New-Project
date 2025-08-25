import os
import logging
from typing import Optional, AsyncGenerator

from fastapi import FastAPI, HTTPException, Header, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from contextlib import asynccontextmanager

from ai import PersonalAI

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Configuration
class Config:
    """Application configuration"""
    PASSWORD: Optional[str] = os.environ.get("NEUROBYTE_PASSWORD")
    AI_NAME: str = os.environ.get("AI_NAME", "NeuroByte AI")
    ALLOWED_ORIGINS: list = os.environ.get("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
    
    @classmethod
    def validate(cls) -> None:
        """Validate required configuration"""
        if not cls.PASSWORD:
            raise ValueError("NEUROBYTE_PASSWORD environment variable is required")

# Pydantic models
class Message(BaseModel):
    """Model for chat messages"""
    text: str
    role: Optional[str] = None

class ChatResponse(BaseModel):
    """Model for chat responses"""
    response: str

class HealthResponse(BaseModel):
    """Model for health check responses"""
    status: str

# Global AI instance
ai_instance: Optional[PersonalAI] = None

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Handle application startup and shutdown events"""
    global ai_instance
    try:
        # Validate configuration
        Config.validate()
        logger.info("Configuration validated successfully")
        
        # Initialize AI instance
        ai_instance = PersonalAI(Config.AI_NAME)
        logger.info(f"AI initialized successfully as {Config.AI_NAME}")
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        raise RuntimeError(f"Configuration error: {e}")
    except Exception as e:
        logger.error(f"Failed to initialize AI: {e}")
        raise RuntimeError(f"AI initialization failed: {e}")
    
    yield
    
    # Cleanup (if needed)
    logger.info("Application shutting down")

# Initialize FastAPI app with lifespan
app = FastAPI(
    title="NeuroByte AI API",
    description="Backend API for NeuroByte AI assistant",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration with specific origins for better security
app.add_middleware(
    CORSMiddleware,
    allow_origins=Config.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type", "X-API-Key"],
)

# Dependency for API key validation
def verify_api_key(x_api_key: str = Header(None)) -> bool:
    """Verify API key from header"""
    if not x_api_key:
        logger.warning("Missing API key in request")
        raise HTTPException(
            status_code=401, 
            detail="API key required",
            headers={"WWW-Authenticate": "API-Key"}
        )
    
    if x_api_key != Config.PASSWORD:
        logger.warning("Invalid API key provided")
        raise HTTPException(status_code=403, detail="Invalid API key")
    
    return True

@app.post("/chat", response_model=ChatResponse)
async def chat(message: Message, api_key: bool = Depends(verify_api_key)) -> ChatResponse:
    """
    Process chat messages and return AI responses
    
    Args:
        message: The message from the user
        api_key: Validated API key (injected by dependency)
        
    Returns:
        ChatResponse: The AI's response
        
    Raises:
        HTTPException: If message is empty or processing fails
    """
    # Validate message
    if not message.text or not message.text.strip():
        raise HTTPException(status_code=400, detail="Message text cannot be empty")
    
    # Check if AI is initialized
    if ai_instance is None:
        logger.error("AI instance not initialized")
        raise HTTPException(status_code=503, detail="Service temporarily unavailable")
    
    try:
        # Log the incoming message (truncated for safety)
        message_preview = message.text[:50] + ("..." if len(message.text) > 50 else "")
        logger.info(f"Processing message: {message_preview}")
        
        # Get response from AI
        reply = ai_instance.respond(message.text, role=message.role)
        logger.info("Message processed successfully")
        
        return ChatResponse(response=reply)
    except Exception as e:
        logger.error(f"Error processing message: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal server error")
@app.options("/chat")
async def chat_options():
    """
    Handle CORS preflight requests for chat endpoint
    """
    return {}

@app.get("/", response_model=dict)
async def home() -> dict:
    """
    Home endpoint
    
    Returns:
        dict: Welcome message
    """
    return {"message": "NeuroByte AI backend is running"}

@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    """
    Health check endpoint
    
    Returns:
        HealthResponse: Status of the application
    """
    return HealthResponse(status="ok")
