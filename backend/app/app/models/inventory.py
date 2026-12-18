"""
Models d'Inventari, Col·leccions i Ubicacions (M02, M05).
"""
from __future__ import annotations

import enum
import uuid
from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import (
    String, Text, Integer, Boolean, DateTime, Enum as SQLEnum,
    ForeignKey, Index, UniqueConstraint, CheckConstraint, Numeric
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


# --- Enums ---

class CardCondition(str, enum.Enum):
    """Estats de conservació estàndards."""
    MINT = "Mint"
    NEAR_MINT = "Near Mint"
    EXCELLENT = "Excellent"
    GOOD = "Good"
    LIGHT_PLAYED = "Light Played"
    PLAYED = "Played"
    POOR = "Poor"


class LocationType(str, enum.Enum):
    """Tipus d'ubicació física."""
    BINDER = "binder"
    BOX = "box"
    SLEEVE = "sleeve"
    TOPLOADER = "toploader"
    DISPLAY = "display"
    SAFE = "safe"
    OTHER = "other"


class MovementReason(str, enum.Enum):
    """Raons de moviment d'exemplars."""
    ORGANIZE = "organize"
    TRADE = "trade"
    SALE = "sale"
    LOAN = "loan"
    AUDIT = "audit"
    OTHER = "other"


# --- Models ---

class Collection(BaseModel):
    """Col·lecció d'usuari (agrupació lògica d'exemplars)."""

    __tablename__ = "collections"

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    total_cards: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    total_value: Mapped[float] = mapped_column(
        Numeric(12, 2),
        default=0,
        nullable=False,
    )

    currency: Mapped[str] = mapped_column(
        String(3),
        default="EUR",
        nullable=False,
    )

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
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

    # Relacions
    owner: Mapped["User"] = relationship(back_populates="collections")
    items: Mapped[List["InventoryItem"]] = relationship(
        back_populates="collection",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_collections_owner_name", "owner_id", "name"),
    )

    def __repr__(self) -> str:
        return f"<Collection(id={self.id}, name={self.name}, cards={self.total_cards})>"


class InventoryItem(BaseModel):
    """Exemplar individual d'una targeta a l'inventari."""

    __tablename__ = "inventory_items"

    card_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
        comment="ID de la targeta al catàleg (pokeum)",
    )

    card_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    card_set_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    card_set_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    card_number: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    card_rarity: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False,
    )

    condition: Mapped[CardCondition] = mapped_column(
        SQLEnum(CardCondition, name="card_condition"),
        default=CardCondition.NEAR_MINT,
        nullable=False,
    )

    language: Mapped[str] = mapped_column(
        String(10),
        default="en",
        nullable=False,
    )

    foil: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    signed: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    graded: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    grade_company: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )

    grade_value: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )

    purchase_price: Mapped[Optional[float]] = mapped_column(
        Numeric(12, 2),
        nullable=True,
    )

    purchase_date: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    current_market_price: Mapped[Optional[float]] = mapped_column(
        Numeric(12, 2),
        nullable=True,
    )

    location_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("locations.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    collection_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("collections.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    album_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("albums.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    notes: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    # Metadades addicionals (preus per condició, llistats, etc.)
    extra_data: Mapped[dict] = mapped_column(
        JSONB,
        default=dict,
        nullable=False,
    )

    # Relacions
    location: Mapped[Optional["Location"]] = relationship(back_populates="items")
    collection: Mapped[Optional["Collection"]] = relationship(back_populates="items")
    album: Mapped[Optional["Album"]] = relationship(back_populates="cards")
    owner: Mapped["User"] = relationship(back_populates="inventory_items")
    movements: Mapped[List["MovementRecord"]] = relationship(
        back_populates="item",
        cascade="all, delete-orphan",
    )
    condition_assessments: Mapped[List["ConditionAssessment"]] = relationship(
        back_populates="item",
        cascade="all, delete-orphan",
    )
    album_positions: Mapped[List["AlbumCard"]] = relationship(
        back_populates="item",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_inventory_owner_card", "owner_id", "card_id"),
        Index("ix_inventory_collection_card", "collection_id", "card_id"),
        Index("ix_inventory_location_card", "location_id", "card_id"),
        CheckConstraint("quantity > 0", name="ck_inventory_quantity_positive"),
    )

    def __repr__(self) -> str:
        return f"<InventoryItem(id={self.id}, card={self.card_name}, qty={self.quantity})>"


class Location(BaseModel):
    """Ubicació física (binder, caixa, safe, etc.)."""

    __tablename__ = "locations"

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    type: Mapped[LocationType] = mapped_column(
        SQLEnum(LocationType, name="location_type"),
        nullable=False,
    )

    parent_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("locations.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    capacity: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )

    description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # Relacions
    parent: Mapped[Optional["Location"]] = relationship(
        back_populates="children",
        remote_side="Location.id",
    )
    children: Mapped[List["Location"]] = relationship(
        back_populates="parent",
        cascade="all, delete-orphan",
    )
    items: Mapped[List["InventoryItem"]] = relationship(back_populates="location")
    movements_from: Mapped[List["MovementRecord"]] = relationship(
        foreign_keys="MovementRecord.from_location_id",
        back_populates="from_location",
    )
    movements_to: Mapped[List["MovementRecord"]] = relationship(
        foreign_keys="MovementRecord.to_location_id",
        back_populates="to_location",
    )

    __table_args__ = (
        Index("ix_locations_owner_parent", "owner_id", "parent_id"),
    )

    def __repr__(self) -> str:
        return f"<Location(id={self.id}, name={self.name}, type={self.type.value})>"


class MovementRecord(BaseModel):
    """Registre de moviment d'un exemplar entre ubicacions."""

    __tablename__ = "movement_records"

    item_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("inventory_items.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    from_location_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("locations.id", ondelete="SET NULL"),
        nullable=True,
    )

    to_location_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("locations.id", ondelete="SET NULL"),
        nullable=True,
    )

    reason: Mapped[MovementReason] = mapped_column(
        SQLEnum(MovementReason, name="movement_reason"),
        nullable=False,
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False,
    )

    performed_by: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    notes: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    # Relacions
    item: Mapped["InventoryItem"] = relationship(back_populates="movements")
    from_location: Mapped[Optional["Location"]] = relationship(
        back_populates="movements_from",
        foreign_keys=[from_location_id],
    )
    to_location: Mapped[Optional["Location"]] = relationship(
        back_populates="movements_to",
        foreign_keys=[to_location_id],
    )

    __table_args__ = (
        Index("ix_movements_item_date", "item_id", "created_at"),
        Index("ix_movements_location_date", "from_location_id", "created_at"),
    )

    def __repr__(self) -> str:
        return f"<MovementRecord(item={self.item_id}, from={self.from_location_id}, to={self.to_location_id})>"


class ConditionAssessment(BaseModel):
    """Avaluació detallada de l'estat d'un exemplar."""

    __tablename__ = "condition_assessments"

    item_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("inventory_items.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    assessed_by: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    overall_condition: Mapped[CardCondition] = mapped_column(
        SQLEnum(CardCondition, name="card_condition"),
        nullable=False,
    )

    centering: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        comment="Centratge 0-100",
    )

    corners: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        comment="Cantons 0-100",
    )

    edges: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        comment="Vores 0-100",
    )

    surface: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        comment="Superfície 0-100",
    )

    notes: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    images: Mapped[List[str]] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
        comment="URLs d'imatges de l'avaluació",
    )

    # Relacions
    item: Mapped["InventoryItem"] = relationship(back_populates="condition_assessments")

    __table_args__ = (
        CheckConstraint("centering BETWEEN 0 AND 100", name="ck_centering_range"),
        CheckConstraint("corners BETWEEN 0 AND 100", name="ck_corners_range"),
        CheckConstraint("edges BETWEEN 0 AND 100", name="ck_edges_range"),
        CheckConstraint("surface BETWEEN 0 AND 100", name="ck_surface_range"),
    )

    def __repr__(self) -> str:
        return f"<ConditionAssessment(item={self.item_id}, condition={self.overall_condition.value})>"