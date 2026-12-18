"""
Base schemas i mixins per Pydantic v2.
"""
from __future__ import annotations

from datetime import datetime
from typing import Any, Generic, List, Optional, TypeVar
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class BaseSchema(BaseModel):
    """Base schema amb configuració comuna."""

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
        use_enum_values=True,
        str_strip_whitespace=True,
        validate_assignment=True,
        extra="ignore",
        json_schema_extra={
            "example": {}
        },
    )


T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):
    """Resposta paginada estàndard."""

    data: List[T]
    pagination: "PaginationMeta"

    model_config = ConfigDict(from_attributes=True)


class PaginationMeta(BaseModel):
    """Metadades de paginació."""

    page: int = Field(ge=1, default=1)
    per_page: int = Field(ge=1, le=100, default=20)
    total: int = Field(ge=0)
    total_pages: int = Field(ge=0)

    @classmethod
    def create(cls, page: int, per_page: int, total: int) -> "PaginationMeta":
        total_pages = (total + per_page - 1) // per_page
        return cls(page=page, per_page=per_page, total=total, total_pages=total_pages)


class ErrorResponse(BaseModel):
    """Resposta d'error estàndard."""

    error: str
    message: str
    details: Optional[dict] = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "error": "VALIDATION_ERROR",
                "message": "Dades d'entrada invàlides",
                "details": {"field": "email", "issue": "format invàlid"}
            }
        }
    )


class UUIDMixin(BaseModel):
    """Mixin per camps UUID."""

    id: UUID


class TimestampMixin(BaseModel):
    """Mixin per timestamps."""

    created_at: datetime
    updated_at: datetime


class SoftDeleteMixin(BaseModel):
    """Mixin per soft delete."""

    is_deleted: bool = False
    deleted_at: Optional[datetime] = None


class BaseResponseSchema(UUIDMixin, TimestampMixin, SoftDeleteMixin, BaseSchema):
    """Schema base per respostes d'entitats."""
    pass