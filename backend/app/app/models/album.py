"""
Models d'Àlbums Virtuals (M08).
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import (
    String, Text, Integer, Boolean, DateTime, ForeignKey, Index, UniqueConstraint
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class Album(BaseModel):
    """Àlbum virtual personalitzat."""

    __tablename__ = "albums"

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    cover_image_url: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )

    is_public: Mapped[bool] = mapped_column(
        default=False,
        nullable=False,
    )

    tags: Mapped[List[str]] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    total_cards: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    total_value: Mapped[float] = mapped_column(
        default=0.0,
        nullable=False,
    )

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # Relacions
    owner: Mapped["User"] = relationship(back_populates="albums")
    cards: Mapped[List["AlbumCard"]] = relationship(
        back_populates="album",
        cascade="all, delete-orphan",
        order_by="AlbumCard.position",
    )

    __table_args__ = (
        Index("ix_albums_owner_name", "owner_id", "name"),
    )

    def __repr__(self) -> str:
        return f"<Album(id={self.id}, name={self.name}, cards={self.total_cards})>"


class AlbumCard(BaseModel):
    """Targeta dins d'un àlbum (posició, pàgina, slot)."""

    __tablename__ = "album_cards"

    album_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("albums.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    item_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("inventory_items.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    position: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
        comment="Posició global a l'àlbum",
    )

    page: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False,
        comment="Número de pàgina",
    )

    slot: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False,
        comment="Slot dins la pàgina",
    )

    # Relacions
    album: Mapped["Album"] = relationship(back_populates="cards")
    item: Mapped["InventoryItem"] = relationship(back_populates="album_positions")

    __table_args__ = (
        UniqueConstraint("album_id", "position", name="uq_album_position"),
        UniqueConstraint("album_id", "item_id", name="uq_album_item"),
        Index("ix_album_cards_album_page", "album_id", "page"),
    )

    def __repr__(self) -> str:
        return f"<AlbumCard(album={self.album_id}, item={self.item_id}, pos={self.position})>"