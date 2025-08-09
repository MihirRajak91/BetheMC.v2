from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
import uvicorn
import logging
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.database import connect_to_mongo, close_mongo_connection
from app.services.qdrant_service import QdrantService
from app.services.llm_service import LLMService
from app.routers import auth, game, story, user

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format=settings.LOG_FORMAT
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    # Startup
    logger.info("🚀 Starting Pokemon Kanto Journey Game Server...")
    
    try:
        # Connect to MongoDB
        await connect_to_mongo()
        logger.info("✅ Connected to MongoDB")
        
        # Initialize Qdrant
        await QdrantService.initialize()
        logger.info("✅ Qdrant service initialized")
        
        # Initialize LLM service
        await LLMService.initialize()
        logger.info("✅ LLM service initialized")
        
        logger.info(f"🎮 Game server ready on {settings.HOST}:{settings.PORT}")
        
    except Exception as e:
        logger.error(f"❌ Failed to initialize services: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("🛑 Shutting down services...")
    await close_mongo_connection()
    logger.info("✅ Graceful shutdown complete")

# Create FastAPI app
app = FastAPI(
    title="Pokemon Kanto Journey Game",
    description="A decision-making adventure game based on the Kanto region anime storyline",
    version=settings.GAME_VERSION,
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url="/redoc" if settings.DEBUG else None,
    lifespan=lifespan
)

# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.DEBUG else ["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["*"] if settings.DEBUG else ["localhost", "127.0.0.1"]
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(user.router, prefix="/api/user", tags=["User Management"])
app.include_router(game.router, prefix="/api/game", tags=["Game Session"])
app.include_router(story.router, prefix="/api/story", tags=["Story Generation"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Pokemon Kanto Journey Game API",
        "version": settings.GAME_VERSION,
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": settings.GAME_VERSION,
        "environment": settings.ENVIRONMENT
    }

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    logger.error(f"Global exception: {exc}")
    return HTTPException(
        status_code=500,
        detail="Internal server error" if not settings.DEBUG else str(exc)
    )

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )
