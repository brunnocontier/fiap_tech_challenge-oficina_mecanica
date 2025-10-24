from dataclasses import dataclass
from typing import Optional


@dataclass
class VeiculoCreateInput:
    placa: str
    marca: str
    modelo: str
    ano: int
    cor: str
    user_id: Optional[str] = None


@dataclass
class VeiculoUpdateInput:
    marca: Optional[str] = None
    modelo: Optional[str] = None
    ano: Optional[int] = None
    cor: Optional[str] = None