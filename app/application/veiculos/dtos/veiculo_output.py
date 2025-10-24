from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class VeiculoOutput:
    id: str
    placa: str
    marca: str
    modelo: str
    ano: int
    cor: str
    user_id: Optional[str] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None