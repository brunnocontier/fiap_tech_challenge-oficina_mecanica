from dataclasses import dataclass
from datetime import datetime
from typing import Literal, Optional

from app.domain.users.value_objects.cpf_cnpj import CpfCnpj
from app.domain.users.value_objects.password import Password


@dataclass
class UserEntity:
    id: str
    email: str
    name: str
    password: Optional[Password] = None
    cpf_cnpj: Optional[CpfCnpj] = None
    phone: Optional[str] = None
    is_active: bool = True
    role: Literal["ADMIN", "CLIENT"] = "CLIENT"
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "email": self.email,
            "name": self.name,
            "cpf_cnpj": self.cpf_cnpj.value if self.cpf_cnpj else None,
            "phone": self.phone,
            "is_active": self.is_active,
            "role": self.role,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
