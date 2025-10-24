from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from app.application.veiculos.dtos import VeiculoOutput


class VeiculoSchema(BaseModel):
    id: str
    placa: str
    marca: str
    modelo: str
    ano: int
    cor: str
    user_id: Optional[str] = None
    is_active: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    @classmethod
    def from_dto(cls, dto: VeiculoOutput) -> "VeiculoSchema":
        return cls(
            id=dto.id,
            placa=dto.placa,
            marca=dto.marca,
            modelo=dto.modelo,
            ano=dto.ano,
            cor=dto.cor,
            user_id=dto.user_id,
            is_active=dto.is_active,
            created_at=dto.created_at,
            updated_at=dto.updated_at,
        )