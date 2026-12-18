"""
Rutes d'Auditoria (M12).
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Annotated, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models.audit import AuditLog
from app.api.routes.auth import get_current_user
from app.schemas.audit import AuditLogResponse, AuditLogFilter

router = APIRouter()


@router.get("", response_model=List[AuditLogResponse], summary="Logs d'auditoria")
async def list_audit_logs(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
    user_id: Optional[UUID] = None,
    action: Optional[str] = None,
    resource_type: Optional[str] = None,
    resource_id: Optional[UUID] = None,
    date_from: Optional[datetime] = None,
    date_to: Optional[datetime] = None,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    """Obté els logs d'auditoria amb filtres."""
    # Verificar permisos: només admin pot veure logs d'altres usuaris
    # Per simplicitat: l'usuari veu els seus propis logs, admin veu tots
    # En implementació real: verificar role

    query = select(AuditLog).where(AuditLog.is_deleted == False)

    # Si no és admin, filtrar per l'usuari actual
    # TODO: implementar verificació de rol admin
    query = query.where(AuditLog.user_id == current_user.id)

    if user_id:
        query = query.where(AuditLog.user_id == user_id)
    if action:
        query = query.where(AuditLog.action == action)
    if resource_type:
        query = query.where(AuditLog.resource_type == resource_type)
    if resource_id:
        query = query.where(AuditLog.resource_id == resource_id)
    if date_from:
        query = query.where(AuditLog.created_at >= date_from)
    if date_to:
        query = query.where(AuditLog.created_at <= date_to)

    query = query.order_by(AuditLog.created_at.desc()).limit(limit).offset(offset)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/stats", summary="Estadístiques d'auditoria")
async def get_audit_stats(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
    days: int = Query(30, ge=1, le=365),
):
    """Obté estadístiques d'auditoria."""
    since = datetime.now(timezone.utc) - timedelta(days=days)

    total_logs = await db.scalar(
        select(func.count(AuditLog.id))
        .where(AuditLog.user_id == current_user.id, AuditLog.created_at >= since)
    ) or 0

    actions_result = await db.execute(
        select(AuditLog.action, func.count(AuditLog.id))
        .where(AuditLog.user_id == current_user.id, AuditLog.created_at >= since)
        .group_by(AuditLog.action)
        .order_by(func.count(AuditLog.id).desc())
    )
    actions = {action: count for action, count in actions_result.all()}

    resource_types_result = await db.execute(
        select(AuditLog.resource_type, func.count(AuditLog.id))
        .where(AuditLog.user_id == current_user.id, AuditLog.created_at >= since)
        .group_by(AuditLog.resource_type)
    )
    resource_types = {rt: count for rt, count in resource_types_result.all()}

    return {
        "total_logs": total_logs,
        "by_action": actions,
        "by_resource_type": resource_types,
        "period_days": days,
    }


# Funció auxiliar per registrar logs d'auditoria (per utilitzar des d'altres rutes)
async def log_audit(
    db: AsyncSession,
    user_id: Optional[UUID],
    action: str,
    resource_type: str,
    resource_id: Optional[UUID] = None,
    details: dict = None,
    request: Request = None,
):
    """Registra una entrada d'auditoria."""
    audit = AuditLog(
        user_id=user_id,
        action=action,
        resource_type=resource_type,
        resource_id=resource_id,
        details=details or {},
        ip_address=request.client.host if request and request.client else None,
        user_agent=request.headers.get("user-agent") if request else None,
    )
    db.add(audit)
    # No fer commit aquí - deixar que el cridant faci commit
    return audit


from datetime import datetime, timezone, timedelta
from fastapi import Request