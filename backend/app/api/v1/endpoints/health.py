from fastapi import APIRouter
from app.core.database import engine

router = APIRouter()

@router.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    db_connected = False
    try:
        # Try to connect to the database
        engine.connect()
        db_connected = True
    except Exception:
        db_connected = False
    
    return {
        "status": "healthy" if db_connected else "unhealthy",
        "database": "connected" if db_connected else "disconnected",
        "service": "Email Intelligence Assistant API"
    }