from fastapi import APIRouter

# Create the main router first
router = APIRouter()

# Include all sub-routers lazily
from app.api.v1 import auth, inventory, albums, duplicates, analytics, export_import, sync, audit, catalog, health

__all__ = [
    "auth",
    "inventory",
    "albums",
    "duplicates",
    "analytics",
    "export_import",
    "sync",
    "audit",
    "catalog",
    "health",
    "router",
]

router.include_router(auth.router, prefix="/auth", tags=["M12 - Seguretat"])
router.include_router(catalog.router, prefix="/catalog", tags=["M01 - Catàleg"])
router.include_router(inventory.router, prefix="/inventory", tags=["M02 - Inventari"])
router.include_router(albums.router, prefix="/albums", tags=["M08 - Àlbums Virtuals"])
router.include_router(duplicates.router, prefix="/duplicates", tags=["M06 - Duplicats"])
router.include_router(analytics.router, prefix="/analytics", tags=["M09 - Analítica"])
router.include_router(export_import.router, prefix="/export", tags=["M10 - Export/Import"])
router.include_router(sync.router, prefix="/sync", tags=["M11 - Multiplataforma"])
router.include_router(audit.router, prefix="/audit", tags=["M12 - Seguretat"])
router.include_router(health.router, prefix="/health", tags=["Health"])