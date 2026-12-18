"""
Schemas de Duplicats (M06).
"""
from __future__ import annotations

from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.base import BaseResponseSchema, BaseSchema, PaginatedResponse
from app.schemas.inventory import InventoryItemResponse


class DuplicatePolicy(str):
    KEEP_BEST_CONDITION = "keep_best_condition"
    KEEP_FIRST = "keep_first"
    KEEP_ALL = "keep_all"
    MANUAL = "manual"


class DuplicateStatus(str):
    PENDING = "pending"
    RESOLVED = "resolved"
    IGNORED = "ignored"


class ResolutionAction(str):
    MERGE = "merge"
    KEEP_SEPARATE = "keep_separate"
    MOVE_TO_ALBUM = "move_to_album"
    TRADE = "trade"
    SELL = "sell"


class DuplicateInstanceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    item_id: str
    is_primary: bool
    condition_score: int
    item: Optional["InventoryItemResponse"] = None


class DuplicateGroupResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    card_id: str
    card_name: str
    card_set_id: str
    policy: str
    status: str
    owner_id: str
    resolved_at: Optional[str] = None
    resolved_by: Optional[str] = None
    resolution_action: Optional[str] = None
    notes: Optional[str] = None
    instances: List[DuplicateInstanceResponse] = []


class DuplicateGroupListResponse(PaginatedResponse[DuplicateGroupResponse]):
    pass


class DuplicateStatsResponse(BaseModel):
    total_groups: int
    pending_groups: int
    total_duplicate_cards: int
    potential_value_recovery: float


class DuplicateResolutionRequest(BaseModel):
    action: str
    keep_item_ids: List[str] = []
    target_album_id: Optional[str] = None
    trade_id: Optional[str] = None
    sale_price: Optional[float] = None
    notes: Optional[str] = None


class DuplicateResolutionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    group_id: str
    action: str
    kept_item_ids: List[str] = []
    moved_to_album_id: Optional[str] = None
    trade_id: Optional[str] = None
    sale_price: Optional[float] = None
    resolved_by: str
    notes: Optional[str] = None
    created_at: str


class DuplicateResolutionResponseList(PaginatedResponse[DuplicateResolutionResponse]):
    pass