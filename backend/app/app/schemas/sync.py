"""
Schemas de Sincronització Multiplataforma (M11).
"""
from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.base import BaseResponseSchema, BaseSchema, PaginatedResponse


class SyncStatusResponse(BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)

    user_id: str
    device_id: str
    device_name: Optional[str] = None
    device_type: Optional[str] = None
    last_sync_at: Optional[datetime] = None
    pending_changes: int
    conflicts_count: int
    last_error: Optional[str] = None
    app_version: Optional[str] = None


class PushSubscriptionCreate(BaseSchema):
    endpoint: str
    p256dh: str
    auth: str
    user_agent: Optional[str] = None
    topics: List[str] = []


class PushSubscriptionResponse(BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)

    user_id: str
    endpoint: str
    p256dh: str
    auth: str
    user_agent: Optional[str] = None
    topics: List[str] = []
    is_active: bool


class PushSubscriptionListResponse(PaginatedResponse[PushSubscriptionResponse]):
    pass


class OfflineQueueItemResponse(BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)

    user_id: str
    device_id: str
    action: str
    resource_type: str
    resource_id: Optional[str] = None
    payload: dict = {}
    retries: int
    max_retries: int
    last_error: Optional[str] = None
    processed_at: Optional[datetime] = None


class OfflineQueueListResponse(PaginatedResponse[OfflineQueueItemResponse]):
    pass


class SyncPushRequest(BaseSchema):
    device_id: str
    device_name: Optional[str] = None
    device_type: Optional[str] = None
    app_version: Optional[str] = None