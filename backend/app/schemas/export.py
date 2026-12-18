from datetime import datetime
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.base import BaseResponseSchema, BaseSchema, PaginatedResponse


class ExportFormat(str):
    CSV = "csv"
    JSON = "json"
    XLSX = "xlsx"
    PDF = "pdf"
    TCGPLAYER = "tcgplayer"
    CARDMARKET = "cardmarket"
    DECKBOX = "deckbox"


class ExportScope(str):
    ALL = "all"
    INVENTORY = "inventory"
    COLLECTION = "collection"
    ALBUM = "album"
    WISHLIST = "wishlist"


class ExportStatus(str):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ImportFormat(str):
    CSV = "csv"
    JSON = "json"
    XLSX = "xlsx"
    TCGPLAYER = "tcgplayer"
    CARDMARKET = "cardmarket"
    DECKBOX = "deckbox"


class ConflictResolution(str):
    SKIP = "skip"
    UPDATE = "update"
    CREATE_NEW = "create_new"


class ImportStatus(str):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class BackupStatus(str):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ExportRequest(BaseSchema):
    format: str
    scope: str = "all"
    collection_id: Optional[str] = None
    album_id: Optional[str] = None
    filters: dict = {}


class ExportResponse(BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)

    owner_id: str
    format: str
    scope: str
    collection_id: Optional[str] = None
    album_id: Optional[str] = None
    filters: dict = {}
    status: str
    download_url: Optional[str] = None
    file_size: Optional[int] = None
    record_count: Optional[int] = None
    error_message: Optional[str] = None
    expires_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None


class ExportJobListResponse(PaginatedResponse[ExportResponse]):
    pass


class ImportFormat(str):
    CSV = "csv"
    JSON = "json"
    XLSX = "xlsx"
    TCGPLAYER = "tcgplayer"
    CARDMARKET = "cardmarket"
    DECKBOX = "deckbox"


class ConflictResolution(str):
    SKIP = "skip"
    UPDATE = "update"
    CREATE_NEW = "create_new"


class ImportStatus(str):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ImportRequest(BaseSchema):
    format: str
    target_collection_id: Optional[str] = None
    conflict_resolution: str = "skip"
    dry_run: bool = True


class ImportError(BaseSchema):
    row: int
    field: str
    message: str


class ImportResult(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    imported: int
    updated: int
    skipped: int
    errors: List[dict] = []


class ImportJobResponse(BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)

    owner_id: str
    format: str
    target_collection_id: Optional[str] = None
    conflict_resolution: str
    dry_run: bool
    status: str
    imported_count: int
    updated_count: int
    skipped_count: int
    errors: List[dict] = []
    error_message: Optional[str] = None
    completed_at: Optional[datetime] = None


class BackupStatus(str):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class BackupRequest(BaseSchema):
    include_images: bool = False
    encryption_password: Optional[str] = None


class BackupResponse(BaseResponseSchema):
    model_config = ConfigDict(from_attributes=True)

    owner_id: str
    include_images: bool
    status: str
    download_url: Optional[str] = None
    file_size: Optional[int] = None
    tables_included: List[str] = []
    record_counts: dict = {}
    error_message: Optional[str] = None
    expires_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None


class BackupJobListResponse(PaginatedResponse[BackupResponse]):
    pass