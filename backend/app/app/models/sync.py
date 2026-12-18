"""
Models de Sincronització Multiplataforma i Notificacions (M11).
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import (
    String, Text, Integer, DateTime, Enum as SQLEnum,
    ForeignKey, Index, JSON, UniqueConstraint
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class SyncStatus(BaseModel):
    """Estat de sincronització per dispositiu."""

    __tablename__ = "sync_status"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    device_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    device_name: Mapped[Optional[str]] = mapped_column(
        String(200),
        nullable=True,
    )

    device_type: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
        comment="web, android, ios",
    )

    last_sync_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    pending_changes: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    conflicts_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    last_error: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    app_version: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )

    # Relacions
    user: Mapped["User"] = relationship()

    __table_args__ = (
        UniqueConstraint("user_id", "device_id", name="uq_sync_device"),
        Index("ix_sync_status_user_synced", "user_id", "last_sync_at"),
    )

    def __repr__(self) -> str:
        return f"<SyncStatus(user={self.user_id}, device={self.device_id}, pending={self.pending_changes})>"


class PushSubscription(BaseModel):
    """Subscripció a notificacions push (WebPush VAPID)."""

    __tablename__ = "push_subscriptions"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    endpoint: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    p256dh: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    auth: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    user_agent: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )

    topics: Mapped[List[str]] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
        comment="Temes subscrits: scans, trades, alerts, etc.",
    )

    is_active: Mapped[bool] = mapped_column(
        default=True,
        nullable=False,
    )

    # Relacions
    user: Mapped["User"] = relationship(back_populates="push_subscriptions")

    __table_args__ = (
        UniqueConstraint("user_id", "endpoint", name="uq_push_endpoint"),
    )

    def __repr__(self) -> str:
        return f"<PushSubscription(user={self.user_id}, topics={self.topics})>"


class OfflineQueueItem(BaseModel):
    """Operació en cua per sincronització offline."""

    __tablename__ = "offline_queue"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    device_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    action: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="create, update, delete, sync",
    )

    resource_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="inventory, album, collection, etc.",
    )

    resource_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        nullable=True,
    )

    payload: Mapped[dict] = mapped_column(
        JSONB,
        default=dict,
        nullable=False,
    )

    retries: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    max_retries: Mapped[int] = mapped_column(
        Integer,
        default=5,
        nullable=False,
    )

    last_error: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    processed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    # Relacions
    user: Mapped["User"] = relationship()

    __table_args__ = (
        Index("ix_offline_queue_user_pending", "user_id", "processed_at"),
        Index("ix_offline_queue_action", "action"),
    )

    def __repr__(self) -> str:
        return f"<OfflineQueueItem(user={self.user_id}, action={self.action}, retries={self.retries})>"