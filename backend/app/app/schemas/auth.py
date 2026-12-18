"""
Schemas d'Autenticació i Usuaris (M12).
"""
from __future__ import annotations

from datetime import datetime
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints
from typing_extensions import Annotated

from app.schemas.base import BaseResponseSchema, BaseSchema, PaginatedResponse


class UserBase(BaseSchema):
    """Camps base d'usuari."""

    email: EmailStr
    username: Annotated[str, StringConstraints(min_length=3, max_length=50)]
    display_name: Annotated[str, StringConstraints(min_length=1, max_length=200)]


class UserCreate(UserBase):
    """Crear nou usuari."""

    password: Annotated[str, StringConstraints(min_length=8, max_length=128)]
    role: Optional[str] = "viewer"


class UserUpdate(BaseSchema):
    """Actualitzar usuari."""

    display_name: Optional[Annotated[str, StringConstraints(min_length=1, max_length=200)]] = None
    avatar_url: Optional[str] = None
    is_active: Optional[bool] = None
    role: Optional[str] = None


class UserResponse(UserBase, BaseResponseSchema):
    """Resposta d'usuari."""

    role: str
    permissions: List[str] = []
    avatar_url: Optional[str] = None
    is_active: bool
    is_verified: bool
    last_login_at: Optional[datetime] = None


class UserListResponse(PaginatedResponse[UserResponse]):
    """Resposta paginada d'usuaris."""
    pass


class LoginRequest(BaseSchema):
    """Petició de login."""

    email: EmailStr
    password: str = Field(min_length=1)
    remember_me: bool = False


class TokenPayload(BaseSchema):
    """Payload del JWT."""

    sub: UUID  # user_id
    email: str
    role: str
    permissions: List[str] = []
    exp: int
    iat: int
    type: str = "access"  # access or refresh


class LoginResponse(BaseSchema):
    """Resposta de login."""

    access_token: str
    refresh_token: str
    token_type: str = "Bearer"
    expires_in: int
    user: UserResponse


class TokenRefreshRequest(BaseSchema):
    """Petició de refresh token."""

    refresh_token: str


class TokenRefreshResponse(BaseSchema):
    """Resposta de refresh token."""

    access_token: str
    refresh_token: str
    token_type: str = "Bearer"
    expires_in: int


class PasswordChangeRequest(BaseSchema):
    """Canvi de contrasenya."""

    current_password: str
    new_password: Annotated[str, StringConstraints(min_length=8, max_length=128)]


class PasswordResetRequest(BaseSchema):
    """Sol·licitud de reset de contrasenya."""

    email: EmailStr


class PasswordResetConfirm(BaseSchema):
    """Confirmació de reset de contrasenya."""

    token: str
    new_password: Annotated[str, StringConstraints(min_length=8, max_length=128)]