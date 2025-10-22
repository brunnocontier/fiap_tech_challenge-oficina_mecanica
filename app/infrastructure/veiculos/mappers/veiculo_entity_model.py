from typing import Optional

from app.domain.veiculos.entities.veiculos_entity import VeiculoEntity
from app.domain.veiculos.value_objects.placa import Placa
from app.infrastructure.veiculos.db.models.veiculo_model import VeiculoModel


def to_entity(model: Optional[VeiculoModel]) -> Optional[VeiculoEntity]:
    """Converte ORM Model para Entity de domínio."""
    if not model:
        return None

    return VeiculoEntity(
        id=model.id,
        placa=Placa(model.placa),
        marca=model.marca,
        modelo=model.modelo,
        ano=model.ano,
        cor=model.cor,
        user_id=model.user_id,
        is_active=model.is_active,
        created_at=model.created_at,
        updated_at=model.updated_at,
    )


def to_model(entity: VeiculoEntity) -> VeiculoModel:
    """Converte Entity para Model."""
    return VeiculoModel(
        id=entity.id,
        placa=str(entity.placa),
        marca=entity.marca,
        modelo=entity.modelo,
        ano=entity.ano,
        cor=entity.cor,
        user_id=entity.user_id,
        is_active=entity.is_active,
        created_at=entity.created_at,
        updated_at=entity.updated_at,
    )

