from dataclasses import dataclass
from datetime import datetime


@dataclass
class UserOutput:
    id: str
    email: str
    name: str
    cpf_cnpj: str
    phone: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


@dataclass
class UserTokenOutput:
    access_token: str
    token_type: str = "Bearer"


@dataclass
class UserAuthenticateOutput:
    user: UserOutput
    token: UserTokenOutput
