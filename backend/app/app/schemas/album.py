"""
Schemas d'Àlbums Virtuals (M08).
"""
from __future__ import annotations

from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, StringConstraints
from typing_extensions import Annotated

from app.schemas.base import BaseResponseSchema, BaseSchema, PaginatedResponse


class AlbumBase(BaseSchema):
    name: Annotated[str, StringConstraints(min_length=1, max_length=200)]
    description: Optional[str] = None
    cover_image_url: Optional[str] = None
    is_public: bool = False
    tags: List[str] = []


class AlbumCreate(AlbumBase):
    pass


class AlbumUpdate(BaseSchema):
    name: Optional[Annotated[str, StringConstraints(min_length=1, max_length=200)]] = None
    description: Optional[str] = None
    cover_image_url: Optional[str] = None
    is_public: Optional[bool] = None
    tags: Optional[List[str]] = None


class AlbumCardBase(BaseSchema):
    item_id: UUID
    position: int = Field(ge=0, default=0)
    page: int = Field(ge=1, default=1)
    slot: int = Field(ge=1, default=1)


class AlbumCardCreate(AlbumCardBase):
    pass


class AlbumCardResponse(AlbumCardBase, BaseResponseSchema):
    album_id: UUID

    model_config = ConfigDict(from_attributes=True)


class AlbumCardListResponse(PaginatedResponse[AlbumCardResponse]):
    pass


class AlbumResponse(AlbumBase, BaseResponseSchema):
    owner_id: UUID
    total_cards: int
    total_value: float

    model_config = ConfigDict(from_attributes=True)


class AlbumListResponse(PaginatedResponse[AlbumResponse]):
    pass


class AlbumDetailResponse(AlbumResponse):
    cards: List[AlbumCardResponse] = []


class AlbumAddCardRequest(BaseSchema):
    item_id: UUID
    position: Optional[int] = None
    page: Optional[int] = None
    slot: Optional[int] = None


class AlbumReorderRequest(BaseSchema):
    cards: List[AlbumCardBase]