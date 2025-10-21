from dataclasses import dataclass
from datetime import datetime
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
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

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
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }