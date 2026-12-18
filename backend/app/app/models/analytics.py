"""
Models d'Analítica i Valoració (M09).
"""
from __future__ import annotations

import uuid
from datetime import date, datetime, timezone
from decimal import Decimal
from typing import Optional

from sqlalchemy import (
    String, Integer, DateTime, Date, ForeignKey, Index, UniqueConstraint, Numeric
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class CollectionValueHistory(BaseModel):
    """Historial de valor diari de la col·lecció."""

    __tablename__ = "collection_value_history"

    collection_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("collections.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    day: Mapped[date] = mapped_column(
        Date,
        nullable=False,
        index=True,
    )

    total_value: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        default=0,
        nullable=False,
    )

    card_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    currency: Mapped[str] = mapped_column(
        String(3),
        default="EUR",
        nullable=False,
    )

    # Relacions
    collection: Mapped["Collection"] = relationship()

    __table_args__ = (
        UniqueConstraint("collection_id", "day", name="uq_collection_value_day"),
        Index("ix_collection_value_history_date", "day"),
    )

    def __repr__(self) -> str:
        return f"<CollectionValueHistory(collection={self.collection_id}, day={self.day}, value={self.total_value})>"


class PriceTrend(BaseModel):
    """Tendència de preu històric d'una targeta."""

    __tablename__ = "price_trends"

    card_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    card_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    card_set_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    day: Mapped[date] = mapped_column(
        Date,
        nullable=False,
        index=True,
    )

    price_normal: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(10, 2),
        nullable=True,
    )

    price_foil: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(10, 2),
        nullable=True,
    )

    price_holofoil: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(10, 2),
        nullable=True,
    )

    currency: Mapped[str] = mapped_column(
        String(3),
        default="EUR",
        nullable=False,
    )

    source: Mapped[str] = mapped_column(
        String(50),
        default="tcgplayer",
        nullable=False,
    )

    __table_args__ = (
        UniqueConstraint("card_id", "day", "currency", "source", name="uq_price_trend"),
        Index("ix_price_trends_card_date", "card_id", "day"),
    )

    def __repr__(self) -> str:
        return f"<PriceTrend(card={self.card_id}, day={self.day}, normal={self.price_normal})>"


class SetCompletionStats(BaseModel):
    """Estadístiques de completació d'un set."""

    __tablename__ = "set_completion_stats"

    collection_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("collections.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    set_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    set_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    set_code: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    owned_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    total_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    completion_percentage: Mapped[float] = mapped_column(
        default=0.0,
        nullable=False,
    )

    missing_cards: Mapped[List[str]] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
        comment="Llista d'IDs de targetes faltants",
    )

    last_updated: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relacions
    collection: Mapped["Collection"] = relationship()

    __table_args__ = (
        UniqueConstraint("collection_id", "set_id", name="uq_set_completion"),
        Index("ix_set_completion_percentage", "completion_percentage"),
    )

    def __repr__(self) -> str:
        return f"<SetCompletionStats(set={self.set_id}, {self.owned_count}/{self.total_count} = {self.completion_percentage:.1f}%)>"