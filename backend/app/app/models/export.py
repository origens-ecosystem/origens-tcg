"""
Models d'Exportació, Importació i Còpies de Seguretat (M10).
"""
from __future__ import annotations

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
    """Formats d'exportació suportats."""
    CSV = "csv"
    JSON = "json"
    XLSX = "xlsx"
    PDF = "pdf"
    TCGPLAYER = "tcgplayer"
    CARDMARKET = "cardmarket"
    DECKBOX = "deckbox"


class ExportScope(str, enum.Enum):
    """Alcance de l'exportació."""
    ALL = "all"
    INVENTORY = "inventory"
    COLLECTION = "collection"
    ALBUM = "album"
    WISHLIST = "wishlist"


class ExportStatus(str, enum.Enum):
    """Estats d'una exportació."""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ImportFormat(str, enum.Enum):
    """Formats d'importació suportats."""
    CSV = "csv"
    JSON = "json"
    XLSX = "xlsx"
    TCGPLAYER = "tcgplayer"
    CARDMARKET = "cardmarket"
    DECKBOX = "deckbox"


class ConflictResolution(str, enum.Enum):
    """Estratègies de resolució de conflictes a la importació."""
    SKIP = "skip"
    UPDATE = "update"
    CREATE_NEW = "create_new"


class ImportStatus(str, enum.Enum):
    """Estats d'una importació."""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class BackupStatus(str, enum.Enum):
    """Estats d'una còpia de seguretat."""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ExportJob(BaseModel):
    """Feina d'exportació asíncrona."""

    __tablename__ = "export_jobs"

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    format: Mapped[ExportFormat] = mapped_column(
        SQLEnum(ExportFormat, name="export_format"),
        nullable=False,
    )

    scope: Mapped[ExportScope] = mapped_column(
        SQLEnum(ExportScope, name="export_scope"),
        default=ExportScope.ALL,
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

    status: Mapped[ExportStatus] = mapped_column(
        SQLEnum(ExportStatus, name="export_status"),
        default=ExportStatus.PENDING,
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

    # Relacions
    owner: Mapped["User"] = relationship()

    __table_args__ = (
        Index("ix_export_jobs_owner_status", "owner_id", "status"),
    )

    def __repr__(self) -> str:
        return f"<ExportJob(id={self.id}, format={self.format.value}, status={self.status.value})>"


class ImportJob(BaseModel):
    """Feina d'importació asíncrona."""

    __tablename__ = "import_jobs"

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    format: Mapped[ImportFormat] = mapped_column(
        SQLEnum(ImportFormat, name="import_format"),
        nullable=False,
    )

    target_collection_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("collections.id", ondelete="SET NULL"),
        nullable=True,
    )

    conflict_resolution: Mapped[ConflictResolution] = mapped_column(
        SQLEnum(ConflictResolution, name="conflict_resolution"),
        default=ConflictResolution.SKIP,
        nullable=False,
    )

    dry_run: Mapped[bool] = mapped_column(
        default=True,
        nullable=False,
    )

    status: Mapped[ImportStatus] = mapped_column(
        SQLEnum(ImportStatus, name="import_status"),
        default=ImportStatus.PENDING,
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

    # Relacions
    owner: Mapped["User"] = relationship()

    __table_args__ = (
        Index("ix_import_jobs_owner_status", "owner_id", "status"),
    )

    def __repr__(self) -> str:
        return f"<ImportJob(id={self.id}, format={self.format.value}, status={self.status.value})>"


class BackupJob(BaseModel):
    """Còpia de seguretat completa."""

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

    status: Mapped[BackupStatus] = mapped_column(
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

    # Relacions
    owner: Mapped["User"] = relationship()

    __table_args__ = (
        Index("ix_backup_jobs_owner_status", "owner_id", "status"),
    )

    def __repr__(self) -> str:
        return f"<BackupJob(id={self.id}, status={self.status.value}, size={self.file_size})>"
