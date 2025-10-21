from dataclasses import dataclass
from typing import Optional


@dataclass
class UserCreateInput:
    email: str
    password: str
    name: str
    cpf_cnpj: Optional[str] = None
    phone: Optional[str] = None


@dataclass
class UserAuthenticateInput:
    email: str
    password: str


@dataclass
class UserUpdateInput:
    name: Optional[str] = None
    phone: Optional[str] = None
    password: Optional[str] = None
