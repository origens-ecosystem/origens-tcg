"""
Configuració centralitzada per ORIGENS Backend.

Tots els valors provenen de variables d'entorn (o .env).
Veure .env.example per valors per defecte.
"""
from __future__ import annotations

from functools import lru_cache
from typing import List, Optional

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configuració de l'aplicació."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --- App ---
    app_name: str = "ORIGENS TCG API"
    app_version: str = "0.1.0"
    debug: bool = False
    environment: str = "development"  # development, staging, production

    # --- Server ---
    host: str = "0.0.0.0"
    port: int = 8001  # Diferent de pokeum (8000)

    # --- CORS ---
    cors_origins: List[str] = Field(
        default_factory=lambda: [
            "http://localhost:3000",
            "http://localhost:5173",
            "http://127.0.0.1:5500",  # Live Server
        ]
    )

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, v: str | List[str]) -> List[str]:
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v

    # --- Database (PostgreSQL) ---
    database_url: str = Field(
        default="postgresql+asyncpg://origens:origens@localhost:5432/origens_tcg"
    )
    database_pool_size: int = 10
    database_max_overflow: int = 20
    database_pool_timeout: int = 30
    database_echo: bool = False

    # --- Redis ---
    redis_url: str = Field(default="redis://localhost:6379/0")
    redis_max_connections: int = 50

    # --- Auth (JWT) ---
    secret_key: str = Field(default="dev-secret-change-in-production-min-32-chars")
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    password_hash_rounds: int = 12

    # --- Pokeum Integration ---
    pokeum_api_url: str = "http://127.0.0.1:8000/api"
    pokeum_timeout: float = 10.0

    # --- File Storage ---
    upload_dir: str = "./uploads"
    max_file_size: int = 10 * 1024 * 1024  # 10MB
    allowed_image_types: List[str] = Field(
        default_factory=lambda: ["image/jpeg", "image/png", "image/webp"]
    )

    # --- Rate Limiting ---
    rate_limit_requests: int = 100
    rate_limit_window_seconds: int = 60

    # --- Logging ---
    log_level: str = "INFO"
    log_format: str = "json"  # json or console

    # --- Monitoring ---
    enable_metrics: bool = True
    metrics_port: int = 9090


@lru_cache
def get_settings() -> Settings:
    """Retorna la configuració (cached)."""
    return Settings()


settings = get_settings()