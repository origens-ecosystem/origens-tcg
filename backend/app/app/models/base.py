"""
Base classes i mixins per models.
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Any, Optional

from sqlalchemy import DateTime, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column


class Base(DeclarativeBase):
    """Base class amb UUID com a PK per defecte."""

    @declared_attr.directive
    def __tablename__(cls) -> str:
        return cls.__name__.lower()


class UUIDMixin:
    """Mixin per afegir id UUID com a primary key."""

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        comment="Identificador únic universal",
    )


class TimestampMixin:
    """Mixin per created_at / updated_at automàtics."""

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
        nullable=False,
        comment="Timestamp de creació",
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
        onupdate=lambda: datetime.now(timezone.utc),
        server_onupdate=func.now(),
        nullable=False,
        comment="Timestamp d'última actualització",
    )


class SoftDeleteMixin:
    """Mixin per soft delete (is_deleted + deleted_at)."""

    is_deleted: Mapped[bool] = mapped_column(
        default=False,
        nullable=False,
        comment="Marca de eliminació lógica",
    )

    deleted_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        comment="Timestamp d'eliminació",
    )


class BaseModel(UUIDMixin, TimestampMixin, SoftDeleteMixin):
    """Model base amb UUID, timestamps i soft delete."""
    pass