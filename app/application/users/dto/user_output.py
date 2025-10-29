from dataclasses import dataclass
from datetime import datetime
from typing import Literal, Optional


@dataclass
class UserOutput:
    id: str
    email: str
    name: str
    role: Literal["ADMIN", "CLIENT"]
    cpf_cnpj: Optional[str] = None
    phone: Optional[str] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


@dataclass
class UserTokenOutput:
    access_token: str
    token_type: str = "Bearer"


@dataclass
class UserAuthenticateOutput:
    user: UserOutput
    token: UserTokenOutput
