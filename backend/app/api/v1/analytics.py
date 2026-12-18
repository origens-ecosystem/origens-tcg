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
from app.models.user import User
from app.api.v1.auth import get_current_user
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
    total_value_result = await db.execute(
        select(func.sum(InventoryItem.current_market_price * InventoryItem.quantity))
        .where(InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    total_value = total_value_result.scalar() or Decimal("0")

    total_cards_result = await db.execute(
        select(func.sum(InventoryItem.quantity))
        .where(InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    total_cards = total_cards_result.scalar() or 0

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

    top_gainers = []
    top_losers = []

    set_completion_result = await db.execute(
        select(SetCompletionStats)
        .where(SetCompletionStats.collection_id.in_(
            select(Collection.id).where(Collection.owner_id == current_user.id)
        ))
        .order_by(SetCompletionStats.completion_percentage.desc())
    )
    set_completion = set_completion_result.scalars().all()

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
        value_change_90d=0.0,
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
    since = datetime.now(timezone.utc) - timedelta(days=days)

    query = select(CollectionValueHistory).where(
        CollectionValueHistory.day >= since,
    )

    if collection_id:
        query = query.where(CollectionValueHistory.collection_id == collection_id)
    else:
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
    since = datetime.now(timezone.utc) - timedelta(days=days)

    query = select(PriceTrend).where(
        PriceTrend.card_id == card_id,
        PriceTrend.day >= since,
    ).order_by(PriceTrend.day.desc())

    result = await db.execute(query)
    trends = result.scalars().all()

    if not trends:
        raise HTTPException(status_code=404, detail="No hi ha dades de preu per aquesta targeta")

    return PriceTrendResponse.model_validate(trends[0])


@router.get("/set-completion", response_model=List[SetCompletionStatsResponse], summary="Completació de sets")
async def get_set_completion(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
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
    query = select(SetCompletionStats).where(
        SetCompletionStats.set_id == set_id,
        SetCompletionStats.collection_id.in_(
            select(Collection.id).where(Collection.owner_id == current_user.id)
        )
    )
    result = await db.execute(query)
    stat = result.scalar_one_or_none()

    if not stat:
        raise HTTPException(status_code=404, detail="Estadístiques no trobades per aquest set")

    return SetCompletionStatsResponse.model_validate(stat)