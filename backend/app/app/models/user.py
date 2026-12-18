"""
Model d'Usuari i Autenticació (M12).
"""
from __future__ import annotations

import enum
import uuid
from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import String, Text, DateTime, Enum as SQLEnum, Index, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class UserRole(str, enum.Enum):
    """Rols d'usuari del sistema."""
    ADMIN = "admin"
    MANAGER = "manager"
    VIEWER = "viewer"
    GUEST = "guest"


class User(BaseModel):
    """Usuari del sistema ORIGENS."""

    __tablename__ = "users"

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False,
    )

    username: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        index=True,
        nullable=False,
    )

    display_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    role: Mapped[UserRole] = mapped_column(
        SQLEnum(UserRole, name="user_role"),
        default=UserRole.VIEWER,
        nullable=False,
    )

    permissions: Mapped[List[str]] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    avatar_url: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )

    is_active: Mapped[bool] = mapped_column(
        default=True,
        nullable=False,
    )

    is_verified: Mapped[bool] = mapped_column(
        default=False,
        nullable=False,
    )

    last_login_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    # Refresh tokens (hashed) per invalidació
    refresh_tokens: Mapped[List[str]] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    # Relacions
    collections: Mapped[List["Collection"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan",
    )

    inventory_items: Mapped[List["InventoryItem"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan",
    )

    albums: Mapped[List["Album"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan",
    )

    audit_logs: Mapped[List["AuditLog"]] = relationship(
        back_populates="user",
    )

    push_subscriptions: Mapped[List["PushSubscription"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_users_email_active", "email", "is_active"),
        Index("ix_users_role", "role"),
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id}, email={self.email}, role={self.role.value})>"