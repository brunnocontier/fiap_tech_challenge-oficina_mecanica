from app.application.veiculos.dtos import VeiculoOutput
from app.domain.veiculos.exceptions.exceptions import VeiculoNotFoundError
from app.domain.veiculos.repositories.veiculos_repository import VeiculoRepository


class VeiculoReadByIdUseCase:
    def __init__(self, repo: VeiculoRepository):
        self.repo = repo

    def execute(self, veiculo_id: str) -> VeiculoOutput:
        veiculo = self.repo.read_by_id(veiculo_id)

        if not veiculo:
            raise VeiculoNotFoundError("Vehicle not found.")

        return VeiculoOutput(
            id=veiculo.id,
            placa=str(veiculo.placa),
            marca=veiculo.marca,
            modelo=veiculo.modelo,
            ano=veiculo.ano,
            cor=veiculo.cor,
            user_id=veiculo.user_id,
            is_active=veiculo.is_active,
            created_at=veiculo.created_at,
            updated_at=veiculo.updated_at,
        )