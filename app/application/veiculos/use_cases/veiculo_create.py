import uuid

from app.application.veiculos.dtos import VeiculoCreateInput, VeiculoOutput
from app.domain.veiculos.entities.veiculos_entity import VeiculoEntity
from app.domain.veiculos.exceptions.exceptions import VeiculoAlreadyExistsError
from app.domain.veiculos.repositories.veiculos_repository import VeiculoRepository
from app.domain.veiculos.value_objects.placa import Placa


class VeiculoCreateUseCase:
    def __init__(self, repo: VeiculoRepository):
        self.repo = repo

    def execute(self, data: VeiculoCreateInput) -> VeiculoOutput:
        existing = self.repo.read_by_placa(Placa(data.placa))
        if existing:
            raise VeiculoAlreadyExistsError("Vehicle with this plate already exists.")

        veiculo = VeiculoEntity(
            id=str(uuid.uuid4()),
            placa=Placa(data.placa),
            marca=data.marca,
            modelo=data.modelo,
            ano=data.ano,
            cor=data.cor,
            user_id=data.user_id,
            is_active=True,
        )

        created = self.repo.create(veiculo)

        return VeiculoOutput(
            id=created.id,
            placa=str(created.placa),
            marca=created.marca,
            modelo=created.modelo,
            ano=created.ano,
            cor=created.cor,
            user_id=created.user_id,
            is_active=created.is_active,
            created_at=created.created_at,
            updated_at=created.updated_at,
        )