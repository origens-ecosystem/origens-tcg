"""
Rutes d'Autenticació i Usuaris (M12).
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Annotated, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import EmailStr
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.database import get_session
from app.models.user import User, UserRole
from app.schemas.auth import (
    LoginRequest,
    LoginResponse,
    TokenRefreshRequest,
    TokenRefreshResponse,
    UserCreate,
    UserResponse,
    UserUpdate,
    TokenPayload,
)

router = APIRouter()

# Security
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer(auto_error=False)


# --- Helpers d'autenticació ---

def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=settings.access_token_expire_minutes))
    to_encode.update({"exp": expire, "iat": datetime.now(timezone.utc), "type": "access"})
    return jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)


def create_refresh_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(days=settings.refresh_token_expire_days))
    to_encode.update({"exp": expire, "iat": datetime.now(timezone.utc), "type": "refresh"})
    return jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)


def decode_token(token: str) -> TokenPayload:
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        return TokenPayload(**payload)
    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invàlid o expirat",
            headers={"WWW-Authenticate": "Bearer"},
        ) from e


async def get_current_user(
    credentials: Annotated[Optional[HTTPAuthorizationCredentials], Depends(security)],
    db: Annotated[AsyncSession, Depends(get_session)],
) -> User:
    """Dependency per obtenir l'usuari actual des del token."""
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Autenticació requerida",
            headers={"WWW-Authenticate": "Bearer"},
        )

    payload = decode_token(credentials.credentials)

    if payload.type != "access":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de tipus incorrecte",
        )

    user_id = payload.sub
    result = await db.execute(select(User).where(User.id == user_id, User.is_deleted == False))
    user = result.scalar_one_or_none()

    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuari no trobat o inactiu",
        )

    return user


async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    """Alias per claredat."""
    return current_user


# --- Rutes ---

@router.post("/login", response_model=LoginResponse, summary="Iniciar sessió")
async def login(
    request: LoginRequest,
    response: Response,
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Autentica l'usuari i retorna access + refresh tokens."""
    # Buscar usuari per email
    result = await db.execute(select(User).where(User.email == request.email, User.is_deleted == False))
    user = result.scalar_one_or_none()

    if not user or not verify_password(request.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credencials incorrectes",
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Usuari inactiu",
        )

    # Crear tokens
    token_data = {
        "sub": user.id,
        "email": user.email,
        "role": user.role.value,
        "permissions": user.permissions,
    }

    access_token = create_access_token(token_data)
    refresh_token = create_refresh_token(token_data)

    # Guardar refresh token (hashed) a l'usuari
    hashed_refresh = hash_password(refresh_token)
    user.refresh_tokens.append(hashed_refresh)
    user.last_login_at = datetime.now(timezone.utc)

    await db.commit()
    await db.refresh(user)

    return LoginResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="Bearer",
        expires_in=settings.access_token_expire_minutes * 60,
        user=UserResponse.model_validate(user),
    )


@router.post("/refresh", response_model=TokenRefreshResponse, summary="Refrescar token d'accés")
async def refresh_token(
    request: TokenRefreshRequest,
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Genera nou access token a partir del refresh token."""
    payload = decode_token(request.refresh_token)

    if payload.type != "refresh":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de tipus incorrecte",
        )

    user_id = payload.sub
    result = await db.execute(select(User).where(User.id == user_id, User.is_deleted == False))
    user = result.scalar_one_or_none()

    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuari no trobat o inactiu",
        )

    # Verificar que el refresh token coincideix (hashed)
    valid = any(pwd_context.verify(request.refresh_token, rt) for rt in user.refresh_tokens)
    if not valid:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token invàlid",
        )

    # Crear nous tokens
    token_data = {
        "sub": user.id,
        "email": user.email,
        "role": user.role.value,
        "permissions": user.permissions,
    }

    access_token = create_access_token(token_data)
    new_refresh_token = create_refresh_token(token_data)

    # Rotar refresh token: eliminar l'antic, afegir el nou
    user.refresh_tokens = [rt for rt in user.refresh_tokens if not pwd_context.verify(request.refresh_token, rt)]
    user.refresh_tokens.append(hash_password(new_refresh_token))

    await db.commit()

    return TokenRefreshResponse(
        access_token=access_token,
        refresh_token=new_refresh_token,
        token_type="Bearer",
        expires_in=settings.access_token_expire_minutes * 60,
    )


@router.post("/logout", summary="Tancar sessió")
async def logout(
    current_user: Annotated[User, Depends(get_current_user)],
    request: TokenRefreshRequest,
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Invalida el refresh token actual."""
    # Eliminar el refresh token usat
    current_user.refresh_tokens = [
        rt for rt in current_user.refresh_tokens
        if not pwd_context.verify(request.refresh_token, rt)
    ]
    await db.commit()
    return {"message": "Sessió tancada correctament"}


@router.get("/me", response_model=UserResponse, summary="Usuari actual")
async def get_me(
    current_user: Annotated[User, Depends(get_current_user)],
):
    """Retorna la informació de l'usuari autenticat."""
    return UserResponse.model_validate(current_user)


@router.patch("/me", response_model=UserResponse, summary="Actualitzar perfil")
async def update_me(
    request: UserUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Actualitza el perfil de l'usuari actual."""
    update_data = request.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(current_user, field, value)

    await db.commit()
    await db.refresh(current_user)
    return UserResponse.model_validate(current_user)


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED, summary="Registrar usuari")
async def register(
    request: UserCreate,
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Registra un nou usuari (públic)."""
    # Verificar email/username únics
    existing = await db.execute(
        select(User).where(
            (User.email == request.email) | (User.username == request.username),
            User.is_deleted == False,
        )
    )
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email o nom d'usuari ja existeix",
        )

    # Crear usuari
    hashed = hash_password(request.password)
    user = User(
        email=request.email,
        username=request.username,
        display_name=request.display_name,
        hashed_password=hashed,
        role=UserRole(request.role) if request.role else UserRole.VIEWER,
    )

    db.add(user)
    await db.commit()
    await db.refresh(user)

    return UserResponse.model_validate(user)