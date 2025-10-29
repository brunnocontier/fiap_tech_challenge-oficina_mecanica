from dataclasses import dataclass
from typing import Literal, Optional


@dataclass
class UserCreateInput:
    email: str
    password: str
    name: str
    cpf_cnpj: Optional[str] = None
    phone: Optional[str] = None
    role: Literal["ADMIN", "CLIENT"] = "CLIENT"


@dataclass
class UserAuthenticateInput:
    email: str
    password: str


@dataclass
class UserUpdateInput:
    name: Optional[str] = None
    phone: Optional[str] = None
    password: Optional[str] = None
