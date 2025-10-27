import datetime
from dataclasses import dataclass, field
from typing import Optional

from app.domain.veiculos.value_objects.placa import Placa


@dataclass
class VeiculoEntity:
    """Entidade que representa um veículo no sistema."""
    id: str
    placa: Placa
    marca: str
    modelo: str
    ano: int
    cor: str
    user_id: Optional[str] = None
    is_active: bool = True
    created_at: datetime.datetime = field(default_factory=datetime.datetime.now)
    updated_at: Optional[datetime.datetime] = None

    def __eq__(self, other) -> bool:
        if not isinstance(other, VeiculoEntity):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "placa": str(self.placa),
            "marca": self.marca,
            "modelo": self.modelo,
            "ano": self.ano,
            "cor": self.cor,
            "user_id": self.user_id,
            "is_active": self.is_active,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }