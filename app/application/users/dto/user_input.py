from dataclasses import dataclass


@dataclass
class UserCreateInput:
    email: str
    password: str
    name: str
    cpf_cnpj: str
    phone: str


@dataclass
class UserAuthenticateInput:
    email: str
    password: str


@dataclass
class UserUpdateInput:
    name: str
    phone: str
    password: str
