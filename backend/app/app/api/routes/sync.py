"""
Rutes de Sincronització Multiplataforma (M11).
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Annotated, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models.sync import SyncStatus, PushSubscription, OfflineQueueItem
from app.api.routes.auth import get_current_user
from app.schemas.sync import (
    SyncStatusResponse,
    PushSubscriptionCreate,
    PushSubscriptionResponse,
    OfflineQueueItemResponse,
    SyncPushRequest,
)

router = APIRouter()


@router.get("/status", response_model=List[SyncStatusResponse], summary="Estat de sincronització")
async def get_sync_status(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Obté l'estat de sincronització de tots els dispositius."""
    result = await db.execute(
        select(SyncStatus).where(SyncStatus.user_id == current_user.id)
    )
    return result.scalars().all()


@router.post("/push", response_model=SyncStatusResponse, summary="Forçar sincronització (push)")
async def push_sync(
    request: SyncPushRequest,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Registra un intent de sincronització (push des del client)."""
    # Buscar o crear estat de sync per aquest dispositiu
    result = await db.execute(
        select(SyncStatus).where(
            SyncStatus.user_id == current_user.id,
            SyncStatus.device_id == request.device_id,
        )
    )
    sync_status = result.scalar_one_or_none()

    if not sync_status:
        sync_status = SyncStatus(
            user_id=current_user.id,
            device_id=request.device_id,
            device_name=request.device_name,
            device_type=request.device_type,
            app_version=request.app_version,
        )
        db.add(sync_status)

    sync_status.last_sync_at = datetime.now(timezone.utc)
    sync_status.pending_changes = 0  # En implementació real: comptar canvis pendents
    sync_status.conflicts_count = 0
    sync_status.last_error = None
    sync_status.app_version = request.app_version

    await db.commit()
    await db.refresh(sync_status)

    return SyncStatusResponse.model_validate(sync_status)


# ============================================================
# NOTIFICACIONS PUSH (WebPush VAPID)
# ============================================================

@router.post("/notifications/subscribe", response_model=PushSubscriptionResponse, status_code=status.HTTP_201_CREATED, summary="Subscriure a notificacions push")
async def subscribe_push(
    request: PushSubscriptionCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Subscriu l'usuari a notificacions push (WebPush VAPID)."""
    # Verificar si ja existeix
    result = await db.execute(
        select(PushSubscription).where(
            PushSubscription.user_id == current_user.id,
            PushSubscription.endpoint == request.endpoint,
        )
    )
    existing = result.scalar_one_or_none()

    if existing:
        # Actualitzar subscripció existent
        existing.p256dh = request.p256dh
        existing.auth = request.auth
        existing.user_agent = request.user_agent
        existing.topics = request.topics
        existing.is_active = True
        await db.commit()
        await db.refresh(existing)
        return PushSubscriptionResponse.model_validate(existing)

    subscription = PushSubscription(
        user_id=current_user.id,
        **request.model_dump(),
    )
    db.add(subscription)
    await db.commit()
    await db.refresh(subscription)

    return PushSubscriptionResponse.model_validate(subscription)


@router.get("/notifications/subscriptions", response_model=List[PushSubscriptionResponse], summary="Llistar subscripcions push")
async def list_push_subscriptions(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Llista les subscripcions push de l'usuari."""
    result = await db.execute(
        select(PushSubscription).where(
            PushSubscription.user_id == current_user.id,
            PushSubscription.is_active == True,
        )
    )
    return result.scalars().all()


@router.delete("/notifications/subscriptions/{endpoint}", status_code=status.HTTP_204_NO_CONTENT, summary="Anul·lar subscripció push")
async def unsubscribe_push(
    endpoint: str,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Anul·la una subscripció push."""
    result = await db.execute(
        select(PushSubscription).where(
            PushSubscription.user_id == current_user.id,
            PushSubscription.endpoint == endpoint,
        )
    )
    sub = result.scalar_one_or_none()

    if not sub:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Subscripció no trobada")

    sub.is_active = False
    await db.commit()


# ============================================================
# CUA OFFLINE
# ============================================================

@router.get("/offline-queue", response_model=List[OfflineQueueItemResponse], summary="Cua d'operacions offline")
async def get_offline_queue(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
    pending_only: bool = Query(True),
):
    """Obté la cua d'operacions pendents de sincronitzar."""
    query = select(OfflineQueueItem).where(OfflineQueueItem.user_id == current_user.id)

    if pending_only:
        query = query.where(OfflineQueueItem.processed_at.is_(None))

    query = query.order_by(OfflineQueueItem.created_at)
    result = await db.execute(query)
    return result.scalars().all()


@router.post("/offline-queue/process", summary="Processar cua offline")
async def process_offline_queue(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Processa totes les operacions pendents de la cua offline."""
    result = await db.execute(
        select(OfflineQueueItem).where(
            OfflineQueueItem.user_id == current_user.id,
            OfflineQueueItem.processed_at.is_(None),
        ).order_by(OfflineQueueItem.created_at)
    )
    items = result.scalars().all()

    processed = 0
    failed = 0

    for item in items:
        try:
            # En implementació real: executar l'acció segons item.action
            # create, update, delete, sync
            await execute_offline_action(item, current_user, db)
            item.processed_at = datetime.now(timezone.utc)
            processed += 1
        except Exception as e:
            item.retries += 1
            item.last_error = str(e)
            if item.retries >= item.max_retries:
                item.processed_at = datetime.now(timezone.utc)  # Marcar com fallat definitivament
            failed += 1

    await db.commit()

    return {"processed": processed, "failed": failed, "total": len(items)}


async def execute_offline_action(item: OfflineQueueItem, user: User, db: AsyncSession):
    """Executa una acció de la cua offline (stub)."""
    # En implementació real: parsejar item.action i item.resource_type
    # i executar l'operació CRUD corresponent
    pass


@router.post("/offline-queue", response_model=OfflineQueueItemResponse, status_code=status.HTTP_201_CREATED, summary="Afegir a cua offline")
async def add_to_offline_queue(
    item: OfflineQueueItemResponse,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Afegir una operació a la cua offline (des del client)."""
    # En implementació real: validar i afegir
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Endpoint per clients mòbils")


from datetime import datetime, timezone
