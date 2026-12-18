"""
Schemas d'Analítica i Valoració (M09).
"""
from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.base import BaseResponseSchema, BaseSchema, PaginatedResponse


class CollectionValueHistoryResponse(BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)

    collection_id: str
    day: date
    total_value: Decimal
    card_count: int
    currency: str


class PriceTrendResponse(BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)

    card_id: str
    card_name: str
    card_set_id: str
    day: date
    price_normal: Optional[Decimal] = None
    price_foil: Optional[Decimal] = None
    price_holofoil: Optional[Decimal] = None
    currency: str
    source: str


class SetCompletionStatsResponse(BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)

    collection_id: str
    set_id: str
    set_name: str
    set_code: str
    owned_count: int
    total_count: int
    completion_percentage: float
    missing_cards: List[str] = []
    last_updated: datetime


class TopCardChange(BaseModel):
    card_id: str
    name: str
    change_percent: float


class AnalyticsSummaryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    total_value: Decimal
    value_change_30d: float
    value_change_90d: float
    top_gainers: List[TopCardChange] = []
    top_losers: List[TopCardChange] = []
    set_completion: List[SetCompletionStatsResponse] = []
    condition_distribution: dict = {}
    rarity_distribution: dict = {}