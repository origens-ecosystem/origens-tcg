import uuid
from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import DateTime, Index, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class BaseModel:
    """Base model with common columns: id, created_at, updated_at, is_deleted, deleted_at"""
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        nullable=False,
    )
    
    is_deleted: Mapped[bool] = mapped_column(
        default=False,
        nullable=False,
    )
    
    deleted_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
    
    __table_args__ = (
        Index("ix_{table}_deleted", "is_deleted"),
        Index("ix_{table}_created", "created_at"),
    )


class Base(DeclarativeBase):
    pass


__all__ = ["BaseModel", "Base"]