from dataclasses import dataclass, field
import datetime
from decimal import Decimal
from typing import Optional


@dataclass
class ServicoEntity:
    id: str
    nome_servico: str
    descricao_servico: str
    preco_servico: Decimal
    prazo_servico: int  # dias úteis
    user_id: Optional[str] = None
    is_active: bool = True
    created_at: datetime.datetime = field(default_factory=datetime.datetime.now)
    updated_at: Optional[datetime.datetime] = None

    def to_dict(self) -> dict:
        return {
            "id": str(self.id),
            "nome_servico": self.nome_servico,
            "descricao_servico": self.descricao_servico,
            "preco_servico": str(self.preco_servico),
            "prazo_servico": self.prazo_servico,
            "user_id": self.user_id,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }