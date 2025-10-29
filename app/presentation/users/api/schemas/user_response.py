from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel

from app.application.users.dto import UserAuthenticateOutput, UserOutput


class UserSchema(BaseModel):
    id: str
    email: str
    name: str
    cpf_cnpj: Optional[str] = None
    phone: Optional[str] = None
    is_active: bool
    role: Literal["ADMIN", "CLIENT"]
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    @classmethod
    def from_dto(cls, dto: UserOutput) -> "UserSchema":
        return cls(
            id=dto.id,
            email=dto.email,
            name=dto.name,
            cpf_cnpj=dto.cpf_cnpj,
            phone=dto.phone,
            is_active=dto.is_active,
            role=dto.role,
            created_at=dto.created_at,
            updated_at=dto.updated_at,
        )


class UserTokenSchema(BaseModel):
    access_token: str
    token_type: str = "Bearer"


class UserAuthenticateSchema(BaseModel):
    user: UserSchema
    token: UserTokenSchema

    @classmethod
    def from_dto(cls, dto: UserAuthenticateOutput) -> "UserAuthenticateSchema":
        return cls(
            user=UserSchema(
                id=dto.user.id,
                email=dto.user.email,
                name=dto.user.name,
                cpf_cnpj=dto.user.cpf_cnpj,
                phone=dto.user.phone,
                is_active=dto.user.is_active,
                role=dto.user.role,
                created_at=dto.user.created_at,
                updated_at=dto.user.updated_at,
            ),
            token=UserTokenSchema(
                access_token=dto.token.access_token,
            ),
        )
