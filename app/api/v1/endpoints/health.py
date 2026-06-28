from fastapi import APIRouter

from app.core.config import settings

router = APIRouter()

@router.get("/health", tags=["Health"])
async def health_check() -> dict:
    return {
        "status": "ok",
        "app": settings.app_name,
        "environment": settings.environment,
    }
