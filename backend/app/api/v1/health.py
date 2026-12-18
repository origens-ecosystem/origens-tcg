from typing import Annotated
from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from redis.asyncio import Redis

from app.database import get_session, get_redis
from app.config import settings

router = APIRouter()


@router.get("", summary="Health check")
async def health_check():
    return {
        "status": "ok",
        "service": "origens-backend",
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
    }


@router.get("/full", summary="Health check complet")
async def full_health_check(
    db: Annotated[AsyncSession, Depends(get_session)],
    redis: Annotated[Redis, Depends(get_redis)],
):
    checks = {}

    # Database
    try:
        await db.execute(text("SELECT 1"))
        checks["database"] = {"status": "ok", "message": "PostgreSQL connectat"}
    except Exception as e:
        checks["database"] = {"status": "error", "message": str(e)}

    # Redis
    try:
        await redis.ping()
        checks["redis"] = {"status": "ok", "message": "Redis connectat"}
    except Exception as e:
        checks["redis"] = {"status": "error", "message": str(e)}

    # Pokeum
    import httpx
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            resp = await client.get(f"{settings.POKEUM_BASE_URL.replace('/api', '')}/health")
            if resp.status_code == 200:
                checks["pokeum"] = {"status": "ok", "message": "Pokeum connectat"}
            else:
                checks["pokeum"] = {"status": "degraded", "message": f"HTTP {resp.status_code}"}
    except Exception as e:
        checks["pokeum"] = {"status": "error", "message": str(e)}

    overall_status = "ok" if all(c["status"] == "ok" for c in checks.values()) else "degraded"

    return {
        "status": overall_status,
        "service": "origens-backend",
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
        "checks": checks,
    }


@router.get("/ready", summary="Readiness probe")
async def readiness(
    db: Annotated[AsyncSession, Depends(get_session)],
):
    try:
        await db.execute(text("SELECT 1"))
        return {"status": "ready"}
    except Exception:
        return {"status": "not ready"}


@router.get("/live", summary="Liveness probe")
async def liveness():
    return {"status": "alive"}