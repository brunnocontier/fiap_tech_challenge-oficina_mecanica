from pydantic import BaseModel


class UserCreateSchema(BaseModel):
    email: str
    password: str
    name: str
    cpf_cnpj: str
    phone: str


class UserLoginSchema(BaseModel):
    email: str
    password: str


class UserUpdateSchema(BaseModel):
    name: str
    phone: str
    password: str
