"""
Models ORM per ORIGENS TCG (M02-M12).

Basats en els esquemes OpenAPI definits a contracts/openapi.yaml.
"""
from __future__ import annotations

from app.models.user import User
from app.models.inventory import (
    Collection,
    InventoryItem,
    Location,
    MovementRecord,
    ConditionAssessment,
)
from app.models.album import Album, AlbumCard
from app.models.duplicate import DuplicateGroup, DuplicateResolution
from app.models.analytics import (
    CollectionValueHistory,
    PriceTrend,
    SetCompletionStats,
)
from app.models.export import ExportJob, ImportJob, BackupJob
from app.models.sync import SyncStatus, PushSubscription, OfflineQueueItem
from app.models.audit import AuditLog

__all__ = [
    # Auth
    "User",
    # M02 - Inventari
    "Collection",
    "InventoryItem",
    "Location",
    "MovementRecord",
    "ConditionAssessment",
    # M08 - Àlbums
    "Album",
    "AlbumCard",
    # M06 - Duplicats
    "DuplicateGroup",
    "DuplicateResolution",
    # M09 - Analítica
    "CollectionValueHistory",
    "PriceTrend",
    "SetCompletionStats",
    # M10 - Export/Import
    "ExportJob",
    "ImportJob",
    "BackupJob",
    # M11 - Multiplataforma
    "SyncStatus",
    "PushSubscription",
    "OfflineQueueItem",
    # M12 - Auditoria
    "AuditLog",
]