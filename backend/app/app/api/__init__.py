"""
API Router principal - Agrupa tots els endpoints M02-M12.
"""
from __future__ import annotations

from fastapi import APIRouter

from app.api.routes import (
    auth,
    inventory,
    albums,
    duplicates,
    analytics,
    export_import,
    sync,
    audit,
)

router = APIRouter()

# M12 - Seguretat (auth)
router.include_router(auth.router, prefix="/auth", tags=["M12 - Seguretat"])

# M02 - Inventari
router.include_router(inventory.router_collections, prefix="/collections", tags=["M02 - Inventari"])
router.include_router(inventory.router_items, prefix="/inventory", tags=["M02 - Inventari"])
router.include_router(inventory.router_locations, prefix="/locations", tags=["M05 - Gestió Física"])
router.include_router(inventory.router_movements, prefix="/movements", tags=["M05 - Gestió Física"])
router.include_router(inventory.router_condition, prefix="/condition", tags=["M05 - Gestió Física"])

# M08 - Àlbums
router.include_router(albums.router, prefix="/albums", tags=["M08 - Àlbums Virtuals"])

# M06 - Duplicats
router.include_router(duplicates.router, prefix="/duplicates", tags=["M06 - Duplicats"])

# M09 - Analítica
router.include_router(analytics.router, prefix="/analytics", tags=["M09 - Analítica"])

# M10 - Export/Import
router.include_router(export_import.router, prefix="/export", tags=["M10 - Export/Import"])

# M11 - Multiplataforma
router.include_router(sync.router, prefix="/sync", tags=["M11 - Multiplataforma"])

# M12 - Auditoria
router.include_router(audit.router, prefix="/audit", tags=["M12 - Seguretat"])