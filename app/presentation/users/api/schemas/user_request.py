from typing import Literal, Optional

from pydantic import BaseModel, field_validator

from app.application.users.dto import UserCreateInput, UserUpdateInput


def validate_cpf(v) -> Optional[str]:
    if v is None:
        return None

    cleaned_cpf = v.replace(".", "").replace("-", "").replace("/", "")
    if not cleaned_cpf.isnumeric():
        raise ValueError("Cpf/Cnpj must contain only numbers and formatting characters. Example: cpf = 123.456.789-00 | cnpj = 12.345.678/0001-00")
    return cleaned_cpf


def validate_phone(v) -> Optional[str]:
    if v is None:
        return None

    cleaned_phone = v.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")
    if not cleaned_phone.isnumeric():
        raise ValueError("Phone must contain only numbers and formatting characters. Example: (12) 34567-8901")
    return cleaned_phone


class UserCreateSchema(BaseModel):
    email: str
    password: str
    name: str
    cpf_cnpj: str
    phone: str
    role: Literal["ADMIN", "CLIENT"] = "CLIENT"

    def to_dto(self) -> UserCreateInput:
        return UserCreateInput(
            email=self.email,
            password=self.password,
            name=self.name,
            cpf_cnpj=self.cpf_cnpj,
            phone=self.phone,
        )

    @field_validator("cpf_cnpj")
    def validate_fields(cls, value):
        return validate_cpf(value)

    @field_validator("phone")
    def validate_phone_field(cls, value):
        return validate_phone(value)


class UserLoginSchema(BaseModel):
    email: str
    password: str


class UserUpdateSchema(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    password: Optional[str] = None

    def to_dto(self) -> UserUpdateInput:
        return UserUpdateInput(
            name=self.name,
            phone=self.phone,
            password=self.password,
        )

    @field_validator("phone")
    def validate_phone_field(cls, value):
        return validate_phone(value)
