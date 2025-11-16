from fastapi import APIRouter
from app.api.v1.endpoints import auth, emails, health

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/api/v1")
api_router.include_router(emails.router, prefix="/api/v1")
api_router.include_router(health.router, prefix="/api/v1")