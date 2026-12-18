from typing import Annotated, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_session
from app.models.album import Album, AlbumCard
from app.models.inventory import InventoryItem
from app.models.user import User
from app.api.v1.auth import get_current_user
from app.schemas.album import (
    AlbumCreate,
    AlbumUpdate,
    AlbumResponse,
    AlbumDetailResponse,
    AlbumCardCreate,
    AlbumCardResponse,
    AlbumAddCardRequest,
    AlbumReorderRequest,
)

router = APIRouter()


@router.get("", response_model=List[AlbumResponse], summary="Llistar àlbums")
async def list_albums(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    result = await db.execute(
        select(Album)
        .where(Album.owner_id == User.id, Album.is_deleted == False)
        .order_by(Album.created_at.desc())
    )
    return result.scalars().all()


@router.post("", response_model=AlbumResponse, status_code=201, summary="Crear àlbum")
async def create_album(
    request: AlbumCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    album = Album(
        **request.model_dump(),
        owner_id=current_user.id,
    )
    db.add(album)
    await db.commit()
    await db.refresh(album)
    return AlbumResponse.model_validate(album)


@router.get("/{album_id}", response_model=AlbumDetailResponse, summary="Detall d'àlbum")
async def get_album(
    album_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    result = await db.execute(
        select(Album)
        .options(selectinload(Album.cards).selectinload(AlbumCard.item))
        .where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    album = result.scalar_one_or_none()

    if not album:
        raise HTTPException(status_code=404, detail="Àlbum no trobat")

    return AlbumDetailResponse.model_validate(album)


@router.patch("/{album_id}", response_model=AlbumResponse, summary="Actualitzar àlbum")
async def update_album(
    album_id: UUID,
    request: AlbumUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    result = await db.execute(
        select(Album)
        .where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    album = result.scalar_one_or_none()

    if not album:
        raise HTTPException(status_code=404, detail="Àlbum no trobat")

    update_data = request.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(album, field, value)

    await db.commit()
    await db.refresh(album)
    return AlbumResponse.model_validate(album)


@router.delete("/{album_id}", status_code=204, summary="Eliminar àlbum")
async def delete_album(
    album_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    result = await db.execute(
        select(Album)
        .where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    album = result.scalar_one_or_none()

    if not album:
        raise HTTPException(status_code=404, detail="Àlbum no trobat")

    album.is_deleted = True
    album.deleted_at = datetime.now(timezone.utc)
    await db.commit()


# ============================================================
# TARGETES DE L'ÀLBUM
# ============================================================

@router.post("/{album_id}/cards", response_model=AlbumCardResponse, status_code=201, summary="Afegir targeta a l'àlbum")
async def add_card_to_album(
    album_id: UUID,
    request: AlbumAddCardRequest,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    album_result = await db.execute(
        select(Album).where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    album = album_result.scalar_one_or_none()
    if not album:
        raise HTTPException(status_code=404, detail="Àlbum no trobat")

    item_result = await db.execute(
        select(InventoryItem)
        .where(InventoryItem.id == request.item_id, InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    item = item_result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Exemplar no trobat")

    existing = await db.execute(
        select(AlbumCard).where(AlbumCard.album_id == album_id, AlbumCard.item_id == request.item_id)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="L'exemplar ja està a l'àlbum")

    if request.position is None:
        max_pos_result = await db.execute(
            select(func.coalesce(func.max(AlbumCard.position), 0))
            .where(AlbumCard.album_id == album_id)
        )
        request.position = (max_pos_result.scalar() or 0) + 1

    if request.page is None:
        request.page = (request.position - 1) // 9 + 1
    if request.slot is None:
        request.slot = ((request.position - 1) % 9) + 1

    album_card = AlbumCard(
        album_id=album_id,
        **request.model_dump(),
    )
    db.add(album_card)

    album.total_cards += 1

    await db.commit()
    await db.refresh(album_card)
    return AlbumCardResponse.model_validate(album_card)


@router.delete("/{album_id}/cards/{item_id}", status_code=204, summary="Treure targeta de l'àlbum")
async def remove_card_from_album(
    album_id: UUID,
    item_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    album_result = await db.execute(
        select(Album).where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    if not album_result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Àlbum no trobat")

    result = await db.execute(
        select(AlbumCard).where(AlbumCard.album_id == album_id, AlbumCard.item_id == item_id)
    )
    album_card = result.scalar_one_or_none()
    if not album_card:
        raise HTTPException(status_code=404, detail="Targeta no trobada a l'àlbum")

    await db.delete(album_card)

    album_result = await db.execute(select(Album).where(Album.id == album_id))
    album = album_result.scalar_one_or_none()
    if album:
        album.total_cards = max(0, album.total_cards - 1)

    await db.commit()


@router.put("/{album_id}/reorder", summary="Reordenar targetes de l'àlbum")
async def reorder_album(
    album_id: UUID,
    request: AlbumReorderRequest,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    album_result = await db.execute(
        select(Album).where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    if not album_result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Àlbum no trobat")

    for i, card_data in enumerate(request.cards):
        await db.execute(
            AlbumCard.__table__.update()
            .where(AlbumCard.album_id == album_id, AlbumCard.item_id == card_data.item_id)
            .values(
                position=i + 1,
                page=(i // 9) + 1,
                slot=(i % 9) + 1,
            )
        )

    await db.commit()
    return {"message": "Àlbum reordenat correctament"}