from typing import Annotated, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_session
from app.models.duplicate import (
    DuplicateGroup,
    DuplicateInstance,
    DuplicateResolution,
    DuplicatePolicy,
    DuplicateStatus,
    ResolutionAction,
)
from app.models.inventory import InventoryItem
from app.models.user import User
from app.api.v1.auth import get_current_user
from app.schemas.duplicate import (
    DuplicateGroupResponse,
    DuplicateInstanceResponse,
    DuplicateResolutionRequest,
    DuplicateResolutionResponse,
    DuplicateStatsResponse,
)

router = APIRouter()


@router.get("", response_model=List[DuplicateGroupResponse], summary="Llistar grups de duplicats")
async def list_duplicate_groups(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
    status: Optional[str] = Query(None, description="Filtrar per estat: pending, resolved, ignored"),
):
    query = select(DuplicateGroup).where(
        DuplicateGroup.owner_id == current_user.id, DuplicateGroup.is_deleted == False
    ).options(selectinload(DuplicateGroup.instances).selectinload(DuplicateInstance.item))

    if status:
        query = query.where(DuplicateGroup.status == status)

    query = query.order_by(DuplicateGroup.created_at.desc())
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/stats", response_model=DuplicateStatsResponse, summary="Estadístiques de duplicats")
async def get_duplicate_stats(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    total_groups = await db.scalar(
        select(func.count(DuplicateGroup.id))
        .where(DuplicateGroup.owner_id == current_user.id, DuplicateGroup.is_deleted == False)
    ) or 0

    pending_groups = await db.scalar(
        select(func.count(DuplicateGroup.id))
        .where(DuplicateGroup.owner_id == current_user.id, DuplicateGroup.is_deleted == False, DuplicateGroup.status == "pending")
    ) or 0

    total_duplicate_cards = await db.scalar(
        select(func.count(DuplicateInstance.id))
        .join(DuplicateGroup)
        .where(DuplicateGroup.owner_id == current_user.id, DuplicateGroup.is_deleted == False)
    ) or 0

    return DuplicateStatsResponse(
        total_groups=total_groups,
        pending_groups=pending_groups,
        total_duplicate_cards=total_duplicate_cards,
        potential_value_recovery=0.0,
    )


@router.get("/{group_id}", response_model=DuplicateGroupResponse, summary="Detall de grup de duplicats")
async def get_duplicate_group(
    group_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    result = await db.execute(
        select(DuplicateGroup)
        .options(selectinload(DuplicateGroup.instances).selectinload(DuplicateInstance.item))
        .where(DuplicateGroup.id == group_id, DuplicateGroup.owner_id == current_user.id, DuplicateGroup.is_deleted == False)
    )
    group = result.scalar_one_or_none()

    if not group:
        raise HTTPException(status_code=404, detail="Grup de duplicats no trobat")

    return DuplicateGroupResponse.model_validate(group)


@router.post("/{group_id}/resolve", response_model=DuplicateGroupResponse, summary="Resoldre grup de duplicats")
async def resolve_duplicate_group(
    group_id: UUID,
    request: DuplicateResolutionRequest,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    result = await db.execute(
        select(DuplicateGroup)
        .options(selectinload(DuplicateGroup.instances))
        .where(DuplicateGroup.id == group_id, DuplicateGroup.owner_id == current_user.id, DuplicateGroup.is_deleted == False)
    )
    group = result.scalar_one_or_none()

    if not group:
        raise HTTPException(status_code=404, detail="Grup de duplicats no trobat")

    if group.status != "pending":
        raise HTTPException(status_code=400, detail="Grup ja resolt o ignorat")

    action = ResolutionAction(request.action)
    kept_ids = [UUID(id) for id in request.keep_item_ids]

    for instance in group.instances:
        if instance.item_id not in kept_ids:
            item_result = await db.execute(
                select(InventoryItem).where(InventoryItem.id == instance.item_id)
            )
            item = item_result.scalar_one_or_none()
            if item:
                item.is_deleted = True
                item.deleted_at = datetime.now(timezone.utc)

    if action == ResolutionAction.MOVE_TO_ALBUM:
        if not request.target_album_id:
            raise HTTPException(status_code=400, detail="target_album_id requerit per move_to_album")

    elif action in (ResolutionAction.TRADE, ResolutionAction.SELL):
        for instance in group.instances:
            if instance.item_id not in kept_ids:
                item_result = await db.execute(
                    select(InventoryItem).where(InventoryItem.id == instance.item_id)
                )
                item = item_result.scalar_one_or_none()
                if item:
                    item.extra_data = item.extra_data or {}
                    item.extra_data["trade_sell_pending"] = True
                    item.extra_data["trade_sell_action"] = action.value

    group.status = "resolved"
    group.resolved_at = datetime.now(timezone.utc)
    group.resolved_by = current_user.email
    group.resolution_action = action.value

    resolution = DuplicateResolution(
        group_id=group.id,
        action=action,
        kept_item_ids=kept_ids,
        moved_to_album_id=request.target_album_id,
        trade_id=request.trade_id,
        sale_price=request.sale_price,
        resolved_by=current_user.email,
        notes=request.notes,
    )
    db.add(resolution)

    for instance in group.instances:
        instance.is_primary = instance.item_id in kept_ids

    await db.commit()

    result = await db.execute(
        select(DuplicateGroup)
        .options(selectinload(DuplicateGroup.instances).selectinload(DuplicateInstance.item))
        .where(DuplicateGroup.id == group_id)
    )
    updated_group = result.scalar_one()

    return DuplicateGroupResponse.model_validate(updated_group)