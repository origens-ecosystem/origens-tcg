from datetime import datetime
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.base import BaseResponseSchema, BaseSchema, PaginatedResponse


class AuditLogResponse(BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)

    user_id: Optional[UUID] = None
    action: str
    resource_type: str
    resource_id: Optional[UUID] = None
    details: dict = {}
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None


class AuditLogListResponse(PaginatedResponse[AuditLogResponse]):
    pass


class AuditLogFilter(BaseSchema):
    user_id: Optional[UUID] = None
    action: Optional[str] = None
    resource_type: Optional[str] = None
    resource_id: Optional[UUID] = None
    date_from: Optional[datetime] = None
    date_to: Optional[datetime] = None