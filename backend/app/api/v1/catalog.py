from typing import Annotated, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models.user import User
from app.api.v1.auth import get_current_user
from app.schemas.catalog import (
    CardSummary,
    CardDetail,
    SetSummary,
    CardSearchResponse,
)

router = APIRouter()


@router.get("", response_model=CardSearchResponse, summary="Cercar targetes")
async def search_cards(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
    q: str = Query(..., description="Text de cerca"),
    set_id: Optional[str] = Query(None),
    rarity: Optional[str] = None,
    type: Optional[str] = None,
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
):
    # En implementació real, aquesta crida aniria a pokeum o TCGdex
    # Per ara retornem dades mock
    return CardSearchResponse(
        data=[],
        pagination={
            "page": page,
            "per_page": per_page,
            "total": 0,
            "total_pages": 0
        }
    )


@router.get("/{card_id}", response_model=CardDetail, summary="Detall d'una targeta")
async def get_card(
    card_id: str,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    # En implementació real, cridaria a pokeum /cards/{card_id}
    raise HTTPException(status_code=404, detail="Targeta no trobada")


@router.get("/{card_id}/image", summary="Imatge de la targeta")
async def get_card_image(
    card_id: str,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    raise HTTPException(status_code=404, detail="Imatge no disponible")


@router.get("/sets", response_model=List[SetSummary], summary="Llistar col·leccions (sets)")
async def list_sets(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
):
    # En implementació real, cridaria a pokeum /sets
    return []


@router.get("/sets/{set_id}", response_model=SetSummary, summary="Detall d'un set")
async def get_set(
    set_id: str,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    raise HTTPException(status_code=404, detail="Set no trobat")