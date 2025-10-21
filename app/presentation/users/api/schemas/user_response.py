from datetime import datetime

from pydantic import BaseModel


class UserSchema(BaseModel):
    id: str
    email: str
    name: str
    cpf_cnpj: str
    phone: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


class UserTokenSchema(BaseModel):
    access_token: str
    token_type: str = "Bearer"


class UserAuthenticateSchema(BaseModel):
    user: UserSchema
    token: UserTokenSchema
