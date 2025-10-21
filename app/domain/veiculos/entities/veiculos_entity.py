from dataclasses import dataclass
from datetime import datetime

from app.domain.veiculos.value_objects.placa import Placa

@dataclass
class Veiculo:
    """Entidade que representa um veículo no sistema."""
    id: str
    placa: Placa
    marca: str
    modelo: str
    ano_fabricacao: int
    ano_modelo: int
    cor: str
    created_at: datetime
    updated_at: datetime