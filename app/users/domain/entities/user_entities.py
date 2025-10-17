from dataclasses import dataclass
from datetime import datetime


@dataclass
class UserEntitie:
    id: str
    email: str
    password: str
    name: str
    cpf_cnpj: str
    phone: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
