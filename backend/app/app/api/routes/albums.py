"""
Rutes d'Àlbums Virtuals (M08).
"""
from __future__ import annotations

from typing import Annotated, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_session
from app.models.album import Album, AlbumCard
from app.models.inventory import InventoryItem
from app.api.routes.auth import get_current_user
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
    """Llista tots els àlbums de l'usuari."""
    result = await db.execute(
        select(Album)
        .where(Album.owner_id == User.id, Album.is_deleted == False)
        .order_by(Album.created_at.desc())
    )
    # Fix: User is not imported correctly, need to use current_user.id
    result = await db.execute(
        select(Album)
        .where(Album.owner_id == current_user.id, Album.is_deleted == False)
        .order_by(Album.created_at.desc())
    )
    return result.scalars().all()


@router.post("", response_model=AlbumResponse, status_code=status.HTTP_201_CREATED, summary="Crear àlbum")
async def create_album(
    request: AlbumCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Crea un nou àlbum virtual."""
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
    """Obté el detall d'un àlbum amb les seves targetes."""
    result = await db.execute(
        select(Album)
        .options(selectinload(Album.cards).selectinload(AlbumCard.item))
        .where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    album = result.scalar_one_or_none()

    if not album:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Àlbum no trobat")

    return AlbumDetailResponse.model_validate(album)


@router.patch("/{album_id}", response_model=AlbumResponse, summary="Actualitzar àlbum")
async def update_album(
    album_id: UUID,
    request: AlbumUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Actualitza un àlbum."""
    result = await db.execute(
        select(Album)
        .where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    album = result.scalar_one_or_none()

    if not album:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Àlbum no trobat")

    update_data = request.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(album, field, value)

    await db.commit()
    await db.refresh(album)
    return AlbumResponse.model_validate(album)


@router.delete("/{album_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar àlbum")
async def delete_album(
    album_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Elimina un àlbum (soft delete)."""
    result = await db.execute(
        select(Album)
        .where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    album = result.scalar_one_or_none()

    if not album:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Àlbum no trobat")

    album.is_deleted = True
    album.deleted_at = datetime.now(timezone.utc)
    await db.commit()


# ============================================================
# TARGETES DE L'ÀLBUM
# ============================================================

@router.post("/{album_id}/cards", response_model=AlbumCardResponse, status_code=status.HTTP_201_CREATED, summary="Afegir targeta a l'àlbum")
async def add_card_to_album(
    album_id: UUID,
    request: AlbumAddCardRequest,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Afegir un exemplar a l'àlbum."""
    # Verificar àlbum
    album_result = await db.execute(
        select(Album).where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    album = album_result.scalar_one_or_none()
    if not album:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Àlbum no trobat")

    # Verificar exemplar
    item_result = await db.execute(
        select(InventoryItem)
        .where(InventoryItem.id == request.item_id, InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    item = item_result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exemplar no trobat")

    # Verificar que no estigui ja a l'àlbum
    existing = await db.execute(
        select(AlbumCard).where(AlbumCard.album_id == album_id, AlbumCard.item_id == request.item_id)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="L'exemplar ja està a l'àlbum")

    # Calcular posició si no s'especifica
    if request.position is None:
        max_pos_result = await db.execute(
            select(func.coalesce(func.max(AlbumCard.position), 0))
            .where(AlbumCard.album_id == album_id)
        )
        request.position = (max_pos_result.scalar() or 0) + 1

    # Si no s'especifica pàgina/slot, calcular
    if request.page is None:
        request.page = (request.position - 1) // 9 + 1  # 9 targetes per pàgina
    if request.slot is None:
        request.slot = ((request.position - 1) % 9) + 1

    album_card = AlbumCard(
        album_id=album_id,
        **request.model_dump(),
    )
    db.add(album_card)

    # Actualitzar comptador
    album.total_cards += 1

    await db.commit()
    await db.refresh(album_card)
    return AlbumCardResponse.model_validate(album_card)


@router.delete("/{album_id}/cards/{item_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Treure targeta de l'àlbum")
async def remove_card_from_album(
    album_id: UUID,
    item_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Treure un exemplar de l'àlbum."""
    # Verificar àlbum
    album_result = await db.execute(
        select(Album).where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    if not album_result.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Àlbum no trobat")

    # Trobar i eliminar
    result = await db.execute(
        select(AlbumCard).where(AlbumCard.album_id == album_id, AlbumCard.item_id == item_id)
    )
    album_card = result.scalar_one_or_none()
    if not album_card:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Targeta no trobada a l'àlbum")

    await db.delete(album_card)

    # Actualitzar comptador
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
    """Reordena les targetes de l'àlbum."""
    # Verificar àlbum
    album_result = await db.execute(
        select(Album).where(Album.id == album_id, Album.owner_id == current_user.id, Album.is_deleted == False)
    )
    if not album_result.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Àlbum no trobat")

    # Actualitzar posicions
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


from datetime import datetime, timezone