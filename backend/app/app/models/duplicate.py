"""
Models de Duplicats (M06).
"""
from __future__ import annotations

import enum
import uuid
from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import (
    String, Text, Integer, Boolean, DateTime, Enum as SQLEnum,
    ForeignKey, Index, UniqueConstraint, JSON
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class DuplicatePolicy(str, enum.Enum):
    """Polítiques de resolució de duplicats."""
    KEEP_BEST_CONDITION = "keep_best_condition"
    KEEP_FIRST = "keep_first"
    KEEP_ALL = "keep_all"
    MANUAL = "manual"


class DuplicateStatus(str, enum.Enum):
    """Estats d'un grup de duplicats."""
    PENDING = "pending"
    RESOLVED = "resolved"
    IGNORED = "ignored"


class ResolutionAction(str, enum.Enum):
    """Accions de resolució."""
    MERGE = "merge"
    KEEP_SEPARATE = "keep_separate"
    MOVE_TO_ALBUM = "move_to_album"
    TRADE = "trade"
    SELL = "sell"


class DuplicateGroup(BaseModel):
    """Grup de targetes duplicades."""

    __tablename__ = "duplicate_groups"

    card_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
        comment="ID de la targeta al catàleg",
    )

    card_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    card_set_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    policy: Mapped[DuplicatePolicy] = mapped_column(
        SQLEnum(DuplicatePolicy, name="duplicate_policy"),
        default=DuplicatePolicy.KEEP_BEST_CONDITION,
        nullable=False,
    )

    status: Mapped[DuplicateStatus] = mapped_column(
        SQLEnum(DuplicateStatus, name="duplicate_status"),
        default=DuplicateStatus.PENDING,
        nullable=False,
        index=True,
    )

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    resolved_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    resolved_by: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )

    resolution_action: Mapped[Optional[ResolutionAction]] = mapped_column(
        SQLEnum(ResolutionAction, name="resolution_action"),
        nullable=True,
    )

    notes: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    # Relacions
    instances: Mapped[List["DuplicateInstance"]] = relationship(
        back_populates="group",
        cascade="all, delete-orphan",
        order_by="DuplicateInstance.condition.desc()",
    )

    __table_args__ = (
        Index("ix_duplicates_owner_status", "owner_id", "status"),
        Index("ix_duplicates_card_owner", "card_id", "owner_id"),
    )

    def __repr__(self) -> str:
        return f"<DuplicateGroup(id={self.id}, card={self.card_name}, status={self.status.value})>"


class DuplicateInstance(BaseModel):
    """Una instància dins un grup de duplicats."""

    __tablename__ = "duplicate_instances"

    group_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("duplicate_groups.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    item_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("inventory_items.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    is_primary: Mapped[bool] = mapped_column(
        default=False,
        nullable=False,
        comment="Marca l'exemplar principal a conservar",
    )

    condition_score: Mapped[int] = mapped_column(
        default=0,
        nullable=False,
        comment="Puntuació d'estat per ordenació (més alt = millor)",
    )

    # Relacions
    group: Mapped["DuplicateGroup"] = relationship(back_populates="instances")
    item: Mapped["InventoryItem"] = relationship()

    __table_args__ = (
        UniqueConstraint("group_id", "item_id", name="uq_duplicate_item"),
    )

    def __repr__(self) -> str:
        return f"<DuplicateInstance(group={self.group_id}, item={self.item_id}, primary={self.is_primary})>"


class DuplicateResolution(BaseModel):
    """Registre de resolució d'un grup de duplicats."""

    __tablename__ = "duplicate_resolutions"

    group_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("duplicate_groups.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    action: Mapped[ResolutionAction] = mapped_column(
        SQLEnum(ResolutionAction, name="resolution_action"),
        nullable=False,
    )

    kept_item_ids: Mapped[List[uuid.UUID]] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    moved_to_album_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("albums.id", ondelete="SET NULL"),
        nullable=True,
    )

    trade_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        nullable=True,
        comment="Referència a trade extern",
    )

    sale_price: Mapped[Optional[float]] = mapped_column(
        nullable=True,
    )

    resolved_by: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    notes: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    # Relacions
    group: Mapped["DuplicateGroup"] = relationship()
    target_album: Mapped[Optional["Album"]] = relationship()

    def __repr__(self) -> str:
        return f"<DuplicateResolution(group={self.group_id}, action={self.action.value})>"