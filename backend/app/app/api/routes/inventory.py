"""
Rutes d'Inventari, Col·leccions i Ubicacions (M02, M05).
"""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Annotated, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_session
from app.models.inventory import (
    Collection,
    InventoryItem,
    Location,
    MovementRecord,
    ConditionAssessment,
    CardCondition,
    LocationType,
    MovementReason,
)
from app.models.user import User
from app.api.routes.auth import get_current_user
from app.schemas.inventory import (
    CollectionCreate,
    CollectionUpdate,
    CollectionResponse,
    CollectionDetailResponse,
    InventoryItemCreate,
    InventoryItemUpdate,
    InventoryItemResponse,
    LocationCreate,
    LocationUpdate,
    LocationResponse,
    MovementRecordCreate,
    MovementRecordResponse,
    ConditionAssessmentCreate,
    ConditionAssessmentResponse,
)

router_collections = APIRouter()
router_items = APIRouter()
router_locations = APIRouter()
router_movements = APIRouter()
router_condition = APIRouter()


# ============================================================
# M02 - COL·LECCIONS
# ============================================================

@router_collections.get("", response_model=List[CollectionResponse], summary="Llistar col·leccions")
async def list_collections(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Llista totes les col·leccions de l'usuari."""
    result = await db.execute(
        select(Collection)
        .where(Collection.owner_id == current_user.id, Collection.is_deleted == False)
        .order_by(Collection.created_at.desc())
    )
    return result.scalars().all()


@router_collections.post("", response_model=CollectionResponse, status_code=status.HTTP_201_CREATED, summary="Crear col·lecció")
async def create_collection(
    request: CollectionCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Crea una nova col·lecció."""
    collection = Collection(
        **request.model_dump(),
        owner_id=current_user.id,
    )
    db.add(collection)
    await db.commit()
    await db.refresh(collection)
    return CollectionResponse.model_validate(collection)


@router_collections.get("/{collection_id}", response_model=CollectionDetailResponse, summary="Detall de col·lecció")
async def get_collection(
    collection_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Obté el detall d'una col·lecció amb els seus elements."""
    result = await db.execute(
        select(Collection)
        .options(selectinload(Collection.items))
        .where(Collection.id == collection_id, Collection.owner_id == current_user.id, Collection.is_deleted == False)
    )
    collection = result.scalar_one_or_none()

    if not collection:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Col·lecció no trobada")

    return CollectionDetailResponse.model_validate(collection)


@router_collections.patch("/{collection_id}", response_model=CollectionResponse, summary="Actualitzar col·lecció")
async def update_collection(
    collection_id: UUID,
    request: CollectionUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Actualitza una col·lecció."""
    result = await db.execute(
        select(Collection)
        .where(Collection.id == collection_id, Collection.owner_id == current_user.id, Collection.is_deleted == False)
    )
    collection = result.scalar_one_or_none()

    if not collection:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Col·lecció no trobada")

    update_data = request.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(collection, field, value)

    await db.commit()
    await db.refresh(collection)
    return CollectionResponse.model_validate(collection)


@router_collections.delete("/{collection_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar col·lecció")
async def delete_collection(
    collection_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Elimina una col·lecció (soft delete)."""
    result = await db.execute(
        select(Collection)
        .where(Collection.id == collection_id, Collection.owner_id == current_user.id, Collection.is_deleted == False)
    )
    collection = result.scalar_one_or_none()

    if not collection:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Col·lecció no trobada")

    collection.is_deleted = True
    collection.deleted_at = datetime.now(timezone.utc)
    await db.commit()


# ============================================================
# M02 - INVENTARI (EXEMPLARS)
# ============================================================

@router_items.get("", response_model=List[InventoryItemResponse], summary="Llistar inventari")
async def list_inventory(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
    condition: Optional[List[str]] = Query(None),
    foil: Optional[bool] = None,
    location_id: Optional[UUID] = None,
    collection_id: Optional[UUID] = None,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    """Llista elements d'inventari amb filtres."""
    query = select(InventoryItem).where(
        InventoryItem.owner_id == current_user.id,
        InventoryItem.is_deleted == False,
    )

    if condition:
        query = query.where(InventoryItem.condition.in_(condition))
    if foil is not None:
        query = query.where(InventoryItem.foil == foil)
    if location_id:
        query = query.where(InventoryItem.location_id == location_id)
    if collection_id:
        query = query.where(InventoryItem.collection_id == collection_id)

    query = query.order_by(InventoryItem.created_at.desc()).limit(limit).offset(offset)
    result = await db.execute(query)
    return result.scalars().all()


@router_items.post("", response_model=InventoryItemResponse, status_code=status.HTTP_201_CREATED, summary="Afegir a l'inventari")
async def create_inventory_item(
    request: InventoryItemCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Afegeix un exemplar a l'inventari."""
    # Validar collection_id si es proporciona
    if request.collection_id:
        result = await db.execute(
            select(Collection).where(Collection.id == request.collection_id, Collection.owner_id == current_user.id)
        )
        if not result.scalar_one_or_none():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Col·lecció no trobada")

    # Validar location_id si es proporciona
    if request.location_id:
        result = await db.execute(
            select(Location).where(Location.id == request.location_id, Location.owner_id == current_user.id)
        )
        if not result.scalar_one_or_none():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ubicació no trobada")

    item = InventoryItem(
        **request.model_dump(),
        owner_id=current_user.id,
    )
    db.add(item)

    # Actualitzar comptadors
    if request.collection_id:
        coll_result = await db.execute(select(Collection).where(Collection.id == request.collection_id))
        collection = coll_result.scalar_one_or_none()
        if collection:
            collection.total_cards += request.quantity

    await db.commit()
    await db.refresh(item)
    return InventoryItemResponse.model_validate(item)


@router_items.get("/{item_id}", response_model=InventoryItemResponse, summary="Detall d'exemplar")
async def get_inventory_item(
    item_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Obté el detall d'un exemplar."""
    result = await db.execute(
        select(InventoryItem)
        .where(InventoryItem.id == item_id, InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    item = result.scalar_one_or_none()

    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exemplar no trobat")

    return InventoryItemResponse.model_validate(item)


@router_items.patch("/{item_id}", response_model=InventoryItemResponse, summary="Actualitzar exemplar")
async def update_inventory_item(
    item_id: UUID,
    request: InventoryItemUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Actualitza un exemplar de l'inventari."""
    result = await db.execute(
        select(InventoryItem)
        .where(InventoryItem.id == item_id, InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    item = result.scalar_one_or_none()

    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exemplar no trobat")

    # Gestionar canvi de col·lecció
    old_collection_id = item.collection_id

    update_data = request.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(item, field, value)

    # Actualitzar comptadors de col·leccions si canvia
    if request.collection_id is not None and request.collection_id != old_collection_id:
        if old_collection_id:
            old_coll = await db.execute(select(Collection).where(Collection.id == old_collection_id))
            old = old_coll.scalar_one_or_none()
            if old:
                old.total_cards = max(0, old.total_cards - item.quantity)

        if request.collection_id:
            new_coll_result = await db.execute(select(Collection).where(Collection.id == request.collection_id))
            new = new_coll_result.scalar_one_or_none()
            if new:
                new.total_cards += item.quantity

    await db.commit()
    await db.refresh(item)
    return InventoryItemResponse.model_validate(item)


@router_items.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar exemplar")
async def delete_inventory_item(
    item_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Elimina un exemplar (soft delete)."""
    result = await db.execute(
        select(InventoryItem)
        .where(InventoryItem.id == item_id, InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    item = result.scalar_one_or_none()

    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exemplar no trobat")

    # Actualitzar comptador de col·lecció
    if item.collection_id:
        coll_result = await db.execute(select(Collection).where(Collection.id == item.collection_id))
        collection = coll_result.scalar_one_or_none()
        if collection:
            collection.total_cards = max(0, collection.total_cards - item.quantity)

    item.is_deleted = True
    item.deleted_at = datetime.now(timezone.utc)
    await db.commit()


# ============================================================
# M05 - UBICACIONS
# ============================================================

@router_locations.get("", response_model=List[LocationResponse], summary="Llistar ubicacions")
async def list_locations(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Llista totes les ubicacions de l'usuari."""
    result = await db.execute(
        select(Location)
        .where(Location.owner_id == current_user.id, Location.is_deleted == False)
        .order_by(Location.name)
    )
    return result.scalars().all()


@router_locations.post("", response_model=LocationResponse, status_code=status.HTTP_201_CREATED, summary="Crear ubicació")
async def create_location(
    request: LocationCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Crea una nova ubicació."""
    # Validar parent_id si es proporciona
    if request.parent_id:
        result = await db.execute(
            select(Location).where(Location.id == request.parent_id, Location.owner_id == current_user.id)
        )
        if not result.scalar_one_or_none():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ubicació pare no trobada")

    location = Location(
        **request.model_dump(),
        owner_id=current_user.id,
    )
    db.add(location)
    await db.commit()
    await db.refresh(location)
    return LocationResponse.model_validate(location)


@router_locations.get("/{location_id}", response_model=LocationResponse, summary="Detall d'ubicació")
async def get_location(
    location_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Obté el detall d'una ubicació."""
    result = await db.execute(
        select(Location)
        .where(Location.id == location_id, Location.owner_id == current_user.id, Location.is_deleted == False)
    )
    location = result.scalar_one_or_none()

    if not location:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ubicació no trobada")

    return LocationResponse.model_validate(location)


@router_locations.patch("/{location_id}", response_model=LocationResponse, summary="Actualitzar ubicació")
async def update_location(
    location_id: UUID,
    request: LocationUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Actualitza una ubicació."""
    result = await db.execute(
        select(Location)
        .where(Location.id == location_id, Location.owner_id == current_user.id, Location.is_deleted == False)
    )
    location = result.scalar_one_or_none()

    if not location:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ubicació no trobada")

    update_data = request.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(location, field, value)

    await db.commit()
    await db.refresh(location)
    return LocationResponse.model_validate(location)


@router_locations.delete("/{location_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar ubicació")
async def delete_location(
    location_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Elimina una ubicació (soft delete)."""
    result = await db.execute(
        select(Location)
        .where(Location.id == location_id, Location.owner_id == current_user.id, Location.is_deleted == False)
    )
    location = result.scalar_one_or_none()

    if not location:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ubicació no trobada")

    location.is_deleted = True
    location.deleted_at = datetime.now(timezone.utc)
    await db.commit()


# ============================================================
# M05 - MOVIMENTS
# ============================================================

@router_movements.post("", response_model=MovementRecordResponse, status_code=status.HTTP_201_CREATED, summary="Registrar moviment")
async def create_movement(
    request: MovementRecordCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Registra un moviment d'exemplar."""
    # Validar item
    item_result = await db.execute(
        select(InventoryItem)
        .where(InventoryItem.id == request.item_id, InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    item = item_result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exemplar no trobat")

    # Validar ubicacions
    if request.from_location_id:
        from_loc = await db.execute(select(Location).where(Location.id == request.from_location_id, Location.owner_id == current_user.id))
        if not from_loc.scalar_one_or_none():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ubicació d'origen no trobada")

    if request.to_location_id:
        to_loc = await db.execute(select(Location).where(Location.id == request.to_location_id, Location.owner_id == current_user.id))
        if not to_loc.scalar_one_or_none():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ubicació de destí no trobada")

    # Verificar quantitat disponible
    if request.quantity > item.quantity:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Quantitat superior a la disponible")

    movement = MovementRecord(
        **request.model_dump(),
    )
    db.add(movement)

    # Actualitzar ubicació de l'exemplar si es mou
    if request.to_location_id:
        item.location_id = request.to_location_id

    # Si es mou tota la quantitat, actualitzar
    if request.quantity >= item.quantity and request.from_location_id and request.to_location_id:
        item.location_id = request.to_location_id

    await db.commit()
    await db.refresh(movement)
    return MovementRecordResponse.model_validate(movement)


@router_movements.get("", response_model=List[MovementRecordResponse], summary="Historial de moviments")
async def list_movements(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
    item_id: Optional[UUID] = None,
    date_from: Optional[datetime] = None,
    date_to: Optional[datetime] = None,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    """Obté l'historial de moviments."""
    query = select(MovementRecord).join(InventoryItem).where(
        InventoryItem.owner_id == current_user.id,
        MovementRecord.is_deleted == False,
    )

    if item_id:
        query = query.where(MovementRecord.item_id == item_id)
    if date_from:
        query = query.where(MovementRecord.created_at >= date_from)
    if date_to:
        query = query.where(MovementRecord.created_at <= date_to)

    query = query.order_by(MovementRecord.created_at.desc()).limit(limit).offset(offset)
    result = await db.execute(query)
    return result.scalars().all()


# ============================================================
# M05 - AVALUACIÓ D'ESTAT
# ============================================================

@router_condition.post("", response_model=ConditionAssessmentResponse, status_code=status.HTTP_201_CREATED, summary="Registrar avaluació")
async def create_condition_assessment(
    request: ConditionAssessmentCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Registra una avaluació d'estat d'un exemplar."""
    # Validar item
    item_result = await db.execute(
        select(InventoryItem)
        .where(InventoryItem.id == request.item_id, InventoryItem.owner_id == current_user.id, InventoryItem.is_deleted == False)
    )
    item = item_result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exemplar no trobat")

    assessment = ConditionAssessment(
        **request.model_dump(),
        assessed_by=current_user.email,
    )
    db.add(assessment)

    # Actualitzar condició global de l'exemplar
    item.condition = request.overall_condition

    await db.commit()
    await db.refresh(assessment)
    return ConditionAssessmentResponse.model_validate(assessment)


@router_condition.get("/item/{item_id}", response_model=List[ConditionAssessmentResponse], summary="Historial d'avaluacions")
async def list_condition_assessments(
    item_id: UUID,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Obté l'historial d'avaluacions d'un exemplar."""
    # Verificar propietat
    item_result = await db.execute(
        select(InventoryItem).where(InventoryItem.id == item_id, InventoryItem.owner_id == current_user.id)
    )
    if not item_result.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exemplar no trobat")

    result = await db.execute(
        select(ConditionAssessment)
        .where(ConditionAssessment.item_id == item_id, ConditionAssessment.is_deleted == False)
        .order_by(ConditionAssessment.created_at.desc())
    )
    return result.scalars().all()


# Import timezone
from datetime import timezone