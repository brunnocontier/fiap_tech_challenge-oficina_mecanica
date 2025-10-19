from dataclasses import dataclass
from datetime import datetime

from app.domain.users.value_objects.cpf_cnpj import CpfCnpj
from app.domain.users.value_objects.password import Password


@dataclass
class UserEntity:
    id: str
    email: str
    password: Password
    name: str
    cpf_cnpj: CpfCnpj
    phone: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
