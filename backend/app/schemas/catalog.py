from typing import List, Optional
from pydantic import BaseModel, ConfigDict, Field

from app.schemas.base import BaseResponseSchema, BaseSchema, PaginatedResponse


class CardSummary(BaseSchema):
    card_id: str
    name: str
    set: dict
    number: str
    rarity: str
    image_url: str


class CardDetail(CardSummary):
    type_line: str
    text: str
    mana_cost: str
    hp: str
    artist: str
    flavor_text: str
    regulation_mark: str
    legalities: dict
    prices: dict
    images: dict


class SetSummary(BaseSchema):
    id: str
    name: str
    code: str
    logo_url: str
    symbol_url: str
    card_count: dict
    release_date: str
    series: str


class CardSearchResponse(PaginatedResponse[CardSummary]):
    pass