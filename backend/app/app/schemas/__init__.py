"""
Schemas Pydantic per validació i serialització (API contracts).

Derivats dels models ORM i de l'OpenAPI spec.
"""
from __future__ import annotations

from app.schemas.base import (
    BaseSchema,
    TimestampMixin,
    UUIDMixin,
    PaginatedResponse,
    ErrorResponse,
)
from app.schemas.auth import (
    UserCreate,
    UserUpdate,
    UserResponse,
    LoginRequest,
    LoginResponse,
    TokenRefreshRequest,
    TokenPayload,
)
from app.schemas.inventory import (
    CollectionCreate,
    CollectionUpdate,
    CollectionResponse,
    InventoryItemCreate,
    InventoryItemUpdate,
    InventoryItemResponse,
    LocationCreate,
    LocationUpdate,
    LocationResponse,
    MovementRecordCreate,
    MovementRecordResponse,
    ConditionAssessmentCreate,
    ConditionAssessmentResponse,
)
from app.schemas.album import (
    AlbumCreate,
    AlbumUpdate,
    AlbumResponse,
    AlbumCardCreate,
    AlbumCardResponse,
)
from app.schemas.duplicate import (
    DuplicateGroupResponse,
    DuplicateInstanceResponse,
    DuplicateResolutionRequest,
    DuplicateResolutionResponse,
    DuplicateStatsResponse,
)
from app.schemas.analytics import (
    CollectionValueHistoryResponse,
    PriceTrendResponse,
    SetCompletionStatsResponse,
    AnalyticsSummaryResponse,
)
from app.schemas.export import (
    ExportRequest,
    ExportResponse,
    ImportRequest,
    ImportResult,
    BackupRequest,
    BackupResponse,
)
from app.schemas.sync import (
    SyncStatusResponse,
    PushSubscriptionCreate,
    PushSubscriptionResponse,
    OfflineQueueItemResponse,
)
from app.schemas.audit import (
    AuditLogResponse,
)

__all__ = [
    # Base
    "BaseSchema",
    "TimestampMixin",
    "UUIDMixin",
    "PaginatedResponse",
    "ErrorResponse",
    # Auth
    "UserCreate",
    "UserUpdate",
    "UserResponse",
    "LoginRequest",
    "LoginResponse",
    "TokenRefreshRequest",
    "TokenPayload",
    # M02 - Inventari
    "CollectionCreate",
    "CollectionUpdate",
    "CollectionResponse",
    "InventoryItemCreate",
    "InventoryItemUpdate",
    "InventoryItemResponse",
    "LocationCreate",
    "LocationUpdate",
    "LocationResponse",
    "MovementRecordCreate",
    "MovementRecordResponse",
    "ConditionAssessmentCreate",
    "ConditionAssessmentResponse",
    # M08 - Àlbums
    "AlbumCreate",
    "AlbumUpdate",
    "AlbumResponse",
    "AlbumCardCreate",
    "AlbumCardResponse",
    # M06 - Duplicats
    "DuplicateGroupResponse",
    "DuplicateInstanceResponse",
    "DuplicateResolutionRequest",
    "DuplicateResolutionResponse",
    "DuplicateStatsResponse",
    # M09 - Analítica
    "CollectionValueHistoryResponse",
    "PriceTrendResponse",
    "SetCompletionStatsResponse",
    "AnalyticsSummaryResponse",
    # M10 - Export/Import
    "ExportRequest",
    "ExportResponse",
    "ImportRequest",
    "ImportResult",
    "BackupRequest",
    "BackupResponse",
    # M11 - Multiplataforma
    "SyncStatusResponse",
    "PushSubscriptionCreate",
    "PushSubscriptionResponse",
    "OfflineQueueItemResponse",
    # M12 - Auditoria
    "AuditLogResponse",
]