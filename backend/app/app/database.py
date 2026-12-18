"""
Connexió a base de dades (SQLite async + Redis opcional).

SQLAlchemy 2.0 async amb aiosqlite.
Redis opcional per cache, sessions i rate limiting.
"""
from __future__ import annotations

from contextlib import asynccontextmanager
from typing import AsyncGenerator, Optional

from redis.asyncio import Redis, ConnectionPool
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import event

from app.config import settings


# --- Base per models ---
class Base(DeclarativeBase):
    """Base class per tots els models ORM."""
    pass


# --- Engine i Session Factory ---
engine: Optional[AsyncEngine] = None
async_session_factory: Optional[async_sessionmaker[AsyncSession]] = None
redis_pool: Optional[ConnectionPool] = None
redis_client: Optional[Redis] = None


def create_engine() -> AsyncEngine:
    """Crea l'engine async de SQLAlchemy."""
    return create_async_engine(
        settings.database_url,
        pool_size=settings.database_pool_size,
        max_overflow=settings.database_max_overflow,
        pool_timeout=settings.database_pool_timeout,
        pool_pre_ping=True,
        echo=settings.database_echo,
    )


def create_redis_pool() -> Optional[ConnectionPool]:
    """Crea el pool de connexions Redis (opcional)."""
    try:
        return ConnectionPool.from_url(
            settings.redis_url,
            max_connections=settings.redis_max_connections,
            decode_responses=True,
        )
    except Exception:
        return None


async def init_db() -> None:
    """Inicialitza connexions a BD i Redis (opcional)."""
    global engine, async_session_factory, redis_pool, redis_client

    engine = create_engine()
    async_session_factory = async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False,
    )

    # Redis opcional per demo
    try:
        redis_pool = create_redis_pool()
        if redis_pool:
            redis_client = Redis(connection_pool=redis_pool)
            await redis_client.ping()
    except Exception:
        redis_pool = None
        redis_client = None

    # Crear taules
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def close_db() -> None:
    """Tanca connexions."""
    global engine, redis_client, redis_pool

    if engine:
        await engine.dispose()
    if redis_client:
        await redis_client.aclose()
    if redis_pool:
        await redis_pool.disconnect()


@asynccontextmanager
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Dependency per obtenir sessió de BD per request."""
    if not async_session_factory:
        await init_db()

    async with async_session_factory() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


async def get_redis() -> Optional[Redis]:
    """Dependency per obtenir client Redis (opcional)."""
    if not redis_client:
        try:
            pool = create_redis_pool()
            if pool:
                client = Redis(connection_pool=pool)
                await client.ping()
                return client
        except Exception:
            pass
    return None


# --- Helpers per scripts ---
async def run_migrations() -> None:
    """Executa migracions Alembic programàticament."""
    from alembic.config import Config
    from alembic import command

    alembic_cfg = Config("alembic.ini")
    command.upgrade(alembic_cfg, "head")


async def drop_all_tables() -> None:
    """Elimina totes les taules (només per testing/dev)."""
    if engine:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)