"""
Schemas d'Inventari, Col·leccions i Ubicacions (M02, M05).
"""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, StringConstraints
from typing_extensions import Annotated

from app.schemas.base import BaseResponseSchema, BaseSchema, PaginatedResponse


# --- Enums (replicats per validació) ---

class CardCondition(str):
    MINT = "Mint"
    NEAR_MINT = "Near Mint"
    EXCELLENT = "Excellent"
    GOOD = "Good"
    LIGHT_PLAYED = "Light Played"
    PLAYED = "Played"
    POOR = "Poor"


class LocationType(str):
    BINDER = "binder"
    BOX = "box"
    SLEEVE = "sleeve"
    TOPLOADER = "toploader"
    DISPLAY = "display"
    SAFE = "safe"
    OTHER = "other"


class MovementReason(str):
    ORGANIZE = "organize"
    TRADE = "trade"
    SALE = "sale"
    LOAN = "loan"
    AUDIT = "audit"
    OTHER = "other"


# --- Col·leccions ---

class CollectionBase(BaseSchema):
    name: Annotated[str, StringConstraints(min_length=1, max_length=200)]
    description: Optional[str] = None
    currency: str = "EUR"
    is_public: bool = False
    tags: List[str] = []


class CollectionCreate(CollectionBase):
    pass


class CollectionUpdate(BaseSchema):
    name: Optional[Annotated[str, StringConstraints(min_length=1, max_length=200)]] = None
    description: Optional[str] = None
    currency: Optional[str] = None
    is_public: Optional[bool] = None
    tags: Optional[List[str]] = None


class CollectionResponse(CollectionBase, BaseResponseSchema):
    owner_id: UUID
    total_cards: int
    total_value: Decimal

    model_config = ConfigDict(from_attributes=True)


class CollectionListResponse(PaginatedResponse[CollectionResponse]):
    pass


class CollectionDetailResponse(CollectionResponse):
    items: List["InventoryItemResponse"] = []


# --- Inventari ---

class InventoryItemBase(BaseSchema):
    card_id: str
    card_name: str
    card_set_id: str
    card_set_name: str
    card_number: str
    card_rarity: str
    quantity: int = Field(ge=1, default=1)
    condition: str = CardCondition.NEAR_MINT
    language: str = "en"
    foil: bool = False
    signed: bool = False
    graded: bool = False
    grade_company: Optional[str] = None
    grade_value: Optional[str] = None
    purchase_price: Optional[Decimal] = None
    purchase_date: Optional[datetime] = None
    location_id: Optional[UUID] = None
    collection_id: Optional[UUID] = None
    album_id: Optional[UUID] = None
    notes: Optional[str] = None


class InventoryItemCreate(InventoryItemBase):
    pass


class InventoryItemUpdate(BaseSchema):
    quantity: Optional[int] = Field(default=None, ge=1)
    condition: Optional[str] = None
    location_id: Optional[UUID] = None
    collection_id: Optional[UUID] = None
    album_id: Optional[UUID] = None
    notes: Optional[str] = None
    current_market_price: Optional[Decimal] = None


class InventoryItemResponse(InventoryItemBase, BaseResponseSchema):
    owner_id: UUID
    location_id: Optional[UUID] = None
    collection_id: Optional[UUID] = None
    album_id: Optional[UUID] = None
    current_market_price: Optional[Decimal] = None
    extra_data: dict = {}

    model_config = ConfigDict(from_attributes=True)


class InventoryItemListResponse(PaginatedResponse[InventoryItemResponse]):
    pass


# --- Ubicacions ---

class LocationBase(BaseSchema):
    name: Annotated[str, StringConstraints(min_length=1, max_length=100)]
    type: str
    parent_id: Optional[UUID] = None
    capacity: Optional[int] = None
    description: Optional[str] = None


class LocationCreate(LocationBase):
    pass


class LocationUpdate(BaseSchema):
    name: Optional[Annotated[str, StringConstraints(min_length=1, max_length=100)]] = None
    type: Optional[str] = None
    parent_id: Optional[UUID] = None
    capacity: Optional[int] = None
    description: Optional[str] = None


class LocationResponse(LocationBase, BaseResponseSchema):
    owner_id: UUID

    model_config = ConfigDict(from_attributes=True)


class LocationListResponse(PaginatedResponse[LocationResponse]):
    pass


# --- Moviments ---

class MovementRecordBase(BaseSchema):
    item_id: UUID
    from_location_id: Optional[UUID] = None
    to_location_id: Optional[UUID] = None
    reason: str
    quantity: int = Field(ge=1, default=1)
    performed_by: str
    notes: Optional[str] = None


class MovementRecordCreate(MovementRecordBase):
    pass


class MovementRecordResponse(MovementRecordBase, BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)


class MovementRecordListResponse(PaginatedResponse[MovementRecordResponse]):
    pass


# --- Avaluació d'Estat ---

class ConditionAssessmentBase(BaseSchema):
    item_id: UUID
    overall_condition: str
    centering: int = Field(ge=0, le=100)
    corners: int = Field(ge=0, le=100)
    edges: int = Field(ge=0, le=100)
    surface: int = Field(ge=0, le=100)
    notes: Optional[str] = None
    images: List[str] = []


class ConditionAssessmentCreate(ConditionAssessmentBase):
    pass


class ConditionAssessmentResponse(ConditionAssessmentBase, BaseResponseSchema):
    assessed_by: str

    model_config = ConfigDict(from_attributes=True)


class ConditionAssessmentListResponse(PaginatedResponse[ConditionAssessmentResponse]):
    pass