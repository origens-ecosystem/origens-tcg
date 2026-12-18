"""
Rutes d'Analítica i Valoració (M09).
"""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from typing import Annotated, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models.analytics import (
    CollectionValueHistory,
    PriceTrend,
    SetCompletionStats,
)
from app.models.inventory import Collection, InventoryItem
from app.api.routes.auth import get_current_user
from app.schemas.analytics import (
    CollectionValueHistoryResponse,
    PriceTrendResponse,
    SetCompletionStatsResponse,
    AnalyticsSummaryResponse,
    TopCardChange,
)

router = APIRouter()


@router.get("/summary", response_model=AnalyticsSummaryResponse, summary="Resum analític")
async def get_analytics_summary(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Obté un resum analític complet de la col·lecció."""
    # Valor total actual
    total_value_result = await db.execute(
        select(func.sum(InventoryItem.current_market_price * InventoryItem.quantity))
        .where(InventoryItem.owner_id == User.id, InventoryItem.is_deleted == False)
    )
    # Fix: User reference
    total_value_result = await db.execute(
        select(func.sum(InventoryItem.current_market_price * InventoryItem.quantity))
        .where(InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    total_value = total_value_result.scalar() or Decimal("0")

    # Comptar targetes totals
    total_cards_result = await db.execute(
        select(func.sum(InventoryItem.quantity))
        .where(InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    total_cards = total_cards_result.scalar() or 0

    # Canvi de valor 30 dies (simplificat)
    thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)
    value_30d_ago_result = await db.execute(
        select(func.sum(InventoryItem.current_market_price * InventoryItem.quantity))
        .where(
            InventoryItem.owner_id == current_user.id,
            InventoryItem.is_deleted == False,
            InventoryItem.created_at <= thirty_days_ago,
        )
    )
    value_30d_ago = value_30d_ago_result.scalar() or Decimal("0")
    value_change_30d = float(total_value - value_30d_ago) if value_30d_ago else 0.0

    # Top gainers/losers - simplificat
    # En una implementació real, es compararien preus històrics
    top_gainers = []
    top_losers = []

    # Completació de sets
    set_completion_result = await db.execute(
        select(SetCompletionStats)
        .where(SetCompletionStats.collection_id.in_(
            select(Collection.id).where(Collection.owner_id == current_user.id)
        ))
        .order_by(SetCompletionStats.completion_percentage.desc())
    )
    set_completion = set_completion_result.scalars().all()

    # Distribucions
    condition_dist = {}
    rarity_dist = {}

    items_result = await db.execute(
        select(InventoryItem.condition, InventoryItem.card_rarity, func.sum(InventoryItem.quantity))
        .where(InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
        .group_by(InventoryItem.condition, InventoryItem.card_rarity)
    )
    for condition, rarity, qty in items_result.all():
        condition_dist[condition.value] = condition_dist.get(condition.value, 0) + qty
        rarity_dist[rarity] = rarity_dist.get(rarity, 0) + qty

    return AnalyticsSummaryResponse(
        total_value=total_value,
        value_change_30d=value_change_30d,
        value_change_90d=0.0,  # TODO: implementar
        top_gainers=top_gainers,
        top_losers=top_losers,
        set_completion=[SetCompletionStatsResponse.model_validate(s) for s in set_completion],
        condition_distribution=condition_dist,
        rarity_distribution=rarity_dist,
    )


@router.get("/value-history", response_model=List[CollectionValueHistoryResponse], summary="Historial de valor")
async def get_value_history(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
    collection_id: Optional[UUID] = None,
    days: int = Query(90, ge=1, le=365),
):
    """Obté l'historial de valor de la col·lecció."""
    since = datetime.now(timezone.utc) - timedelta(days=days)

    query = select(CollectionValueHistory).where(
        CollectionValueHistory.day >= since,
    )

    if collection_id:
        query = query.where(CollectionValueHistory.collection_id == collection_id)
    else:
        # Filtrar per col·leccions de l'usuari
        user_collection_ids = select(Collection.id).where(Collection.owner_id == current_user.id)
        query = query.where(CollectionValueHistory.collection_id.in_(user_collection_ids))

    query = query.order_by(CollectionValueHistory.day.desc())
    result = await db.execute(query)
    return [CollectionValueHistoryResponse.model_validate(r) for r in result.scalars().all()]


@router.get("/price-trends/{card_id}", response_model=PriceTrendResponse, summary="Tendència de preu")
async def get_price_trend(
    card_id: str,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
    days: int = Query(90, ge=1, le=365),
):
    """Obté la tendència de preu d'una targeta."""
    since = datetime.now(timezone.utc) - timedelta(days=days)

    query = select(PriceTrend).where(
        PriceTrend.card_id == card_id,
        PriceTrend.day >= since,
    ).order_by(PriceTrend.day.desc())

    result = await db.execute(query)
    trends = result.scalars().all()

    if not trends:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No hi ha dades de preu per aquesta targeta")

    # Retornar la més recent
    return PriceTrendResponse.model_validate(trends[0])


@router.get("/set-completion", response_model=List[SetCompletionStatsResponse], summary="Completació de sets")
async def get_set_completion(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Obté l'estat de completació de tots els sets."""
    query = select(SetCompletionStats).where(
        SetCompletionStats.collection_id.in_(
            select(Collection.id).where(Collection.owner_id == current_user.id)
        )
    ).order_by(SetCompletionStats.completion_percentage.desc())

    result = await db.execute(query)
    return [SetCompletionStatsResponse.model_validate(r) for r in result.scalars().all()]


@router.get("/set-completion/{set_id}", response_model=SetCompletionStatsResponse, summary="Completació d'un set")
async def get_set_completion_detail(
    set_id: str,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Obté la completació d'un set específic."""
    query = select(SetCompletionStats).where(
        SetCompletionStats.set_id == set_id,
        SetCompletionStats.collection_id.in_(
            select(Collection.id).where(Collection.owner_id == current_user.id)
        )
    )
    result = await db.execute(query)
    stat = result.scalar_one_or_none()

    if not stat:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Estadístiques no trobades per aquest set")

    return SetCompletionStatsResponse.model_validate(stat)


from datetime import datetime, timezone