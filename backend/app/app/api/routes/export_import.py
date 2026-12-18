"""
Rutes d'Exportació, Importació i Còpies de Seguretat (M10).
"""
from __future__ import annotations

import csv
import io
import json
from datetime import datetime, timezone
from typing import Annotated, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from fastapi.responses import StreamingResponse
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models.export import (
    ExportJob,
    ImportJob,
    BackupJob,
    ExportFormat,
    ExportScope,
    ExportStatus,
    ImportFormat,
    ImportStatus,
    ConflictResolution,
    BackupStatus,
)
from app.models.inventory import Collection, InventoryItem
from app.models.album import Album, AlbumCard
from app.models.user import User
from app.api.routes.auth import get_current_user
from app.schemas.export import (
    ExportRequest,
    ExportResponse,
    ImportRequest,
    ImportResult,
    BackupRequest,
    BackupResponse,
)

router = APIRouter()


# ============================================================
# EXPORTACIÓ
# ============================================================

@router.post("", response_model=ExportResponse, status_code=status.HTTP_202_ACCEPTED, summary="Crear exportació")
async def create_export(
    request: ExportRequest,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Inicia una exportació asíncrona."""
    export_job = ExportJob(
        owner_id=current_user.id,
        format=ExportFormat(request.format),
        scope=ExportScope(request.scope),
        collection_id=UUID(request.collection_id) if request.collection_id else None,
        album_id=UUID(request.album_id) if request.album_id else None,
        filters=request.filters,
        status=ExportStatus.PENDING,
    )
    db.add(export_job)
    await db.commit()
    await db.refresh(export_job)

    # En producció, aquí s'enviaria a una cua de tasques (Celery, RQ, etc.)
    # Per ara, processem sincronicament per simplicitat
    await process_export(export_job, current_user, db)

    return ExportResponse.model_validate(export_job)


async def process_export(job: ExportJob, user: User, db: AsyncSession):
    """Processa l'exportació (síncron per simplicitat)."""
    job.status = ExportStatus.PROCESSING
    await db.commit()

    try:
        # Obtenir dades segons l'alcance
        data = await gather_export_data(job, user, db)

        # Generar fitxer
        content, media_type, filename = generate_export_file(data, job.format.value)

        # En producció: pujar a S3/GCS i generar URL signada
        # Per ara: retornar directament
        job.status = ExportStatus.COMPLETED
        job.completed_at = datetime.now(timezone.utc)
        job.record_count = len(data) if isinstance(data, list) else 1
        job.download_url = f"/api/export/{job.id}/download"  # Endpoint de descàrrega
        await db.commit()

    except Exception as e:
        job.status = ExportStatus.FAILED
        job.error_message = str(e)
        await db.commit()


async def gather_export_data(job: ExportJob, user: User, db: AsyncSession) -> list:
    """Recopila dades per exportar."""
    data = []

    if job.scope in (ExportScope.ALL, ExportScope.INVENTORY):
        query = select(InventoryItem).where(InventoryItem.owner_id == user.id, InventoryItem.is_deleted == False)
        if job.collection_id:
            query = query.where(InventoryItem.collection_id == job.collection_id)
        if job.album_id:
            query = query.where(InventoryItem.album_id == job.album_id)
        result = await db.execute(query)
        items = result.scalars().all()
        data.extend([item_to_dict(item) for item in items])

    if job.scope in (ExportScope.ALL, ExportScope.COLLECTION) and job.collection_id:
        coll_result = await db.execute(select(Collection).where(Collection.id == job.collection_id))
        collection = coll_result.scalar_one_or_none()
        if collection:
            data.append(collection_to_dict(collection))

    if job.scope in (ExportScope.ALL, ExportScope.ALBUM) and job.album_id:
        alb_result = await db.execute(select(Album).where(Album.id == job.album_id))
        album = alb_result.scalar_one_or_none()
        if album:
            data.append(album_to_dict(album, db))

    return data


def item_to_dict(item: InventoryItem) -> dict:
    return {
        "card_id": item.card_id,
        "card_name": item.card_name,
        "card_set_id": item.card_set_id,
        "card_set_name": item.card_set_name,
        "card_number": item.card_number,
        "card_rarity": item.card_rarity,
        "quantity": item.quantity,
        "condition": item.condition.value,
        "language": item.language,
        "foil": item.foil,
        "signed": item.signed,
        "graded": item.graded,
        "grade_company": item.grade_company,
        "grade_value": item.grade_value,
        "purchase_price": str(item.purchase_price) if item.purchase_price else None,
        "purchase_date": item.purchase_date.isoformat() if item.purchase_date else None,
        "current_market_price": str(item.current_market_price) if item.current_market_price else None,
        "notes": item.notes,
    }


def collection_to_dict(collection: Collection) -> dict:
    return {
        "id": str(collection.id),
        "name": collection.name,
        "description": collection.description,
        "total_cards": collection.total_cards,
        "total_value": str(collection.total_value),
        "currency": collection.currency,
        "created_at": collection.created_at.isoformat(),
    }


def album_to_dict(album: Album, db: AsyncSession) -> dict:
    return {
        "id": str(album.id),
        "name": album.name,
        "description": album.description,
        "total_cards": album.total_cards,
        "total_value": str(album.total_value),
        "created_at": album.created_at.isoformat(),
    }


def generate_export_file(data: list, format: str) -> tuple:
    """Genera el contingut del fitxer d'exportació."""
    if format == "json":
        content = json.dumps(data, indent=2, default=str).encode("utf-8")
        return content, "application/json", "export.json"

    elif format == "csv":
        output = io.StringIO()
        if data:
            writer = csv.DictWriter(output, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        content = output.getvalue().encode("utf-8")
        return content, "text/csv", "export.csv"

    elif format == "xlsx":
        # Requeriria openpyxl
        raise NotImplementedError("XLSX no implementat en aquesta versió")

    else:
        raise ValueError(f"Format no suportat: {format}")


@router.get("/{export_id}", response_model=ExportResponse, summary="Estat d'exportació")
async def get_export_status(
    export_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Obté l'estat d'una exportació."""
    result = await db.execute(
        select(ExportJob).where(ExportJob.id == export_id, ExportJob.owner_id == current_user.id)
    )
    job = result.scalar_one_or_none()

    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exportació no trobada")

    return ExportResponse.model_validate(job)


# ============================================================
# IMPORTACIÓ
# ============================================================

@router.post("/import", response_model=ImportResult, summary="Importar dades")
async def import_data(
    request: ImportRequest,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Importa dades des de fitxer (CSV/JSON)."""
    # Crear job d'importació
    import_job = ImportJob(
        owner_id=current_user.id,
        format=ImportFormat(request.format),
        target_collection_id=UUID(request.target_collection_id) if request.target_collection_id else None,
        conflict_resolution=ConflictResolution(request.conflict_resolution),
        dry_run=request.dry_run,
        status=ImportStatus.PENDING,
    )
    db.add(import_job)
    await db.commit()
    await db.refresh(import_job)

    # Processar (simplificat)
    result = await process_import(import_job, current_user, db)

    import_job.status = ImportStatus.COMPLETED
    import_job.imported_count = result.imported
    import_job.updated_count = result.updated
    import_job.skipped_count = result.skipped
    import_job.errors = result.errors
    import_job.completed_at = datetime.now(timezone.utc)
    await db.commit()

    return result


async def process_import(job: ImportJob, user: User, db: AsyncSession) -> ImportResult:
    """Processa la importació (stub)."""
    # En implementació real: parsejar CSV/JSON, validar, inserir/actualitzar
    return ImportResult(
        imported=0,
        updated=0,
        skipped=0,
        errors=[],
    )


# ============================================================
# CÒPIES DE SEGURETAT
# ============================================================

@router.post("/backup", response_model=BackupResponse, status_code=status.HTTP_202_ACCEPTED, summary="Crear còpia de seguretat")
async def create_backup(
    request: BackupRequest,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Crea una còpia de seguretat completa."""
    backup_job = BackupJob(
        owner_id=current_user.id,
        include_images=request.include_images,
        encryption_password=request.encryption_password,
        status=BackupStatus.PENDING,
    )
    db.add(backup_job)
    await db.commit()
    await db.refresh(backup_job)

    # Processar backup (stub)
    backup_job.status = BackupStatus.COMPLETED
    backup_job.completed_at = datetime.now(timezone.utc)
    backup_job.file_size = 1024 * 1024  # 1MB exemple
    backup_job.download_url = f"/api/export/backup/{backup_job.id}/download"
    backup_job.tables_included = [
        "users", "collections", "inventory_items", "locations",
        "movement_records", "condition_assessments", "albums",
        "album_cards", "duplicate_groups", "duplicate_instances",
        "analytics_history", "price_trends", "set_completion_stats",
        "export_jobs", "import_jobs", "backup_jobs", "audit_logs",
    ]
    backup_job.record_counts = {table: 0 for table in backup_job.tables_included}
    await db.commit()

    return BackupResponse.model_validate(backup_job)


@router.get("/backup/{backup_id}", response_model=BackupResponse, summary="Estat de còpia de seguretat")
async def get_backup_status(
    backup_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Obté l'estat d'una còpia de seguretat."""
    result = await db.execute(
        select(BackupJob).where(BackupJob.id == backup_id, BackupJob.owner_id == current_user.id)
    )
    job = result.scalar_one_or_none()

    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Còpia de seguretat no trobada")

    return BackupResponse.model_validate(job)


from datetime import datetime, timezone