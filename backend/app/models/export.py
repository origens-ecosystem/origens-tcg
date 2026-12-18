import enum
import uuid
from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import (
    String, Text, Integer, DateTime, Enum as SQLEnum,
    ForeignKey, Index, JSON
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class ExportFormat(str, enum.Enum):
    CSV = "csv"
    JSON = "json"
    XLSX = "xlsx"
    PDF = "pdf"
    TCGPLAYER = "tcgplayer"
    CARDMARKET = "cardmarket"
    DECKBOX = "deckbox"


class ExportScope(str, enum.Enum):
    ALL = "all"
    INVENTORY = "inventory"
    COLLECTION = "collection"
    ALBUM = "album"
    WISHLIST = "wishlist"


class ExportStatus(str, enum.Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ImportFormat(str, enum.Enum):
    CSV = "csv"
    JSON = "json"
    XLSX = "xlsx"
    TCGPLAYER = "tcgplayer"
    CARDMARKET = "cardmarket"
    DECKBOX = "deckbox"


class ConflictResolution(str, enum.Enum):
    SKIP = "skip"
    UPDATE = "update"
    CREATE_NEW = "create_new"


class ImportStatus(str, enum.Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class BackupStatus(str, enum.Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ExportJob(BaseModel):
    __tablename__ = "export_jobs"

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    format: Mapped[str] = mapped_column(
        SQLEnum(ExportFormat, name="export_format"),
        nullable=False,
    )

    scope: Mapped[str] = mapped_column(
        SQLEnum(ExportScope, name="export_scope"),
        default="all",
        nullable=False,
    )

    collection_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("collections.id", ondelete="SET NULL"),
        nullable=True,
    )

    album_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("albums.id", ondelete="SET NULL"),
        nullable=True,
    )

    filters: Mapped[dict] = mapped_column(
        JSONB,
        default=dict,
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        SQLEnum(ExportStatus, name="export_status"),
        default="pending",
        nullable=False,
        index=True,
    )

    download_url: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )

    file_size: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )

    record_count: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )

    error_message: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    expires_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    completed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    # Relationships
    owner: Mapped["User"] = relationship()

    __table_args__ = (
        Index("ix_export_jobs_owner_status", "owner_id", "status"),
    )

    def __repr__(self) -> str:
        return f"<ExportJob(id={self.id}, format={self.format}, status={self.status})>"


class ImportJob(BaseModel):
    __tablename__ = "import_jobs"

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    format: Mapped[str] = mapped_column(
        SQLEnum(ImportFormat, name="import_format"),
        nullable=False,
    )

    target_collection_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("collections.id", ondelete="SET NULL"),
        nullable=True,
    )

    conflict_resolution: Mapped[str] = mapped_column(
        SQLEnum(ConflictResolution, name="conflict_resolution"),
        default="skip",
        nullable=False,
    )

    dry_run: Mapped[bool] = mapped_column(
        default=True,
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        SQLEnum(ImportStatus, name="import_status"),
        default="pending",
        nullable=False,
        index=True,
    )

    imported_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    updated_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    skipped_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    errors: Mapped[List[dict]] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    error_message: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    completed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    # Relationships
    owner: Mapped["User"] = relationship()

    __table_args__ = (
        Index("ix_import_jobs_owner_status", "owner_id", "status"),
    )

    def __repr__(self) -> str:
        return f"<ImportJob(id={self.id}, format={self.format}, status={self.status})>"


class BackupStatus(str, enum.Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class BackupJob(BaseModel):
    __tablename__ = "backup_jobs"

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    include_images: Mapped[bool] = mapped_column(
        default=False,
        nullable=False,
    )

    encryption_password: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        SQLEnum(BackupStatus, name="backup_status"),
        default=BackupStatus.PENDING,
        nullable=False,
        index=True,
    )

    download_url: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )

    file_size: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )

    tables_included: Mapped[List[str]] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    record_counts: Mapped[dict] = mapped_column(
        JSONB,
        default=dict,
        nullable=False,
    )

    error_message: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    expires_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    completed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    # Relationships
    owner: Mapped["User"] = relationship()

    __table_args__ = (
        Index("ix_backup_jobs_owner_status", "owner_id", "status"),
    )

    def __repr__(self) -> str:
        return f"<BackupJob(id={self.id}, status={self.status}, size={self.file_size})>"
