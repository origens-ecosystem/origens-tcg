"""
ORIGENS TCG Backend API - Punt d'entrada principal.

Mòduls: M02-M12 (Inventari, Scanner, Photo Studio, Gestió Física, Duplicats,
Dashboard, Àlbums, Analítica, Export/Import, Multiplataforma, Seguretat)

Integració amb pokeum (M01, M03) via HTTP a http://127.0.0.1:8000/api
"""
from __future__ import annotations

import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config import settings
from app.database import init_db, close_db, get_session, get_redis
from app.api import router as api_router

# Configurar logging
logging.basicConfig(
    level=getattr(logging, settings.log_level.upper()),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Gestió del cicle de vida de l'aplicació."""
    logger.info("Iniciant ORIGENS TCG Backend...")

    # Inicialitzar BD i Redis
    await init_db()
    logger.info("Base de dades i Redis connectats")

    yield

    # Tancar connexions
    await close_db()
    logger.info("Connexions tancades")


def create_app() -> FastAPI:
    """Crea i configura l'aplicació FastAPI."""

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="API Backend per ORIGENS TCG (M02-M12). Integració amb pokeum per M01/M03.",
        docs_url="/docs" if settings.debug else None,
        redoc_url="/redoc" if settings.debug else None,
        openapi_url="/openapi.json" if settings.debug else None,
        lifespan=lifespan,
    )

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Exception handlers
    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": "HTTP_ERROR",
                "message": exc.detail,
                "details": {"path": str(request.url.path)}
            },
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={
                "error": "VALIDATION_ERROR",
                "message": "Dades d'entrada invàlides",
                "details": exc.errors(),
            },
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        logger.exception("Error no gestionat: %s", exc)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "error": "INTERNAL_ERROR",
                "message": "Error intern del servidor",
                "details": {"path": str(request.url.path)} if settings.debug else {},
            },
        )

    # Health check (públic)
    @app.get("/health", tags=["Health"])
    async def health_check():
        """Health check endpoint."""
        return {
            "status": "ok",
            "service": "origens-backend",
            "version": settings.app_version,
            "environment": settings.environment,
        }

    # Incloure router principal
    app.include_router(api_router, prefix="/api")

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level=settings.log_level.lower(),
    )