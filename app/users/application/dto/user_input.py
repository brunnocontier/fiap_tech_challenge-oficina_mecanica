from dataclasses import dataclass


@dataclass
class CreateUserInput:
    email: str
    password: str
    name: str
    cpf_cnpj: str
    phone: str


@dataclass
class AuthenticateUserInput:
    email: str
    password: str


@dataclass
class UpdateUserInput:
    name: str
    phone: str
