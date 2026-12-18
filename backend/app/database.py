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


class Base(DeclarativeBase):
    pass


engine: Optional[AsyncEngine] = None
async_session_factory: Optional[async_sessionmaker[AsyncSession]] = None
redis_pool: Optional[ConnectionPool] = None
redis_client: Optional[Redis] = None


def create_engine() -> AsyncEngine:
    return create_async_engine(
        settings.DATABASE_URL,
        pool_size=settings.DATABASE_POOL_SIZE,
        max_overflow=settings.DATABASE_MAX_OVERFLOW,
        pool_timeout=settings.DATABASE_POOL_TIMEOUT,
        pool_pre_ping=True,
        echo=settings.DATABASE_ECHO,
    )


def create_redis_pool() -> ConnectionPool:
    return ConnectionPool.from_url(
        settings.REDIS_URL,
        max_connections=settings.REDIS_MAX_CONNECTIONS,
        decode_responses=True,
    )


async def init_db() -> None:
    global engine, async_session_factory, redis_pool, redis_client

    engine = create_engine()
    async_session_factory = async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False,
    )

    redis_pool = create_redis_pool()
    redis_client = Redis(connection_pool=redis_pool)

    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Test Redis connection
    await redis_client.ping()


async def close_db() -> None:
    global engine, redis_client, redis_pool

    if engine:
        await engine.dispose()
    if redis_client:
        await redis_client.aclose()
    if redis_pool:
        await redis_pool.disconnect()


@asynccontextmanager
async def get_session() -> AsyncGenerator[AsyncSession, None]:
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


async def get_redis() -> Redis:
    if not redis_client:
        await init_db()
    return redis_client