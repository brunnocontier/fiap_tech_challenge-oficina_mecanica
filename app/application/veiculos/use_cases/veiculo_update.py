from app.application.veiculos.dtos import VeiculoOutput, VeiculoUpdateInput
from app.domain.veiculos.exceptions.exceptions import VeiculoNotFoundError
from app.domain.veiculos.repositories.veiculos_repository import VeiculoRepository


class VeiculoUpdateUseCase:
    def __init__(self, repo: VeiculoRepository):
        self.repo = repo

    def execute(self, veiculo_id: str, data: VeiculoUpdateInput) -> VeiculoOutput:
        veiculo = self.repo.read_by_id(veiculo_id)

        if not veiculo:
            raise VeiculoNotFoundError("Vehicle not found.")

        # Atualizar apenas campos fornecidos
        if data.marca:
            veiculo.marca = data.marca
        if data.modelo:
            veiculo.modelo = data.modelo
        if data.ano:
            veiculo.ano = data.ano
        if data.cor:
            veiculo.cor = data.cor

        # Persistir alterações
        updated = self.repo.update(veiculo)

        return VeiculoOutput(
            id=updated.id,
            placa=str(updated.placa),
            marca=updated.marca,
            modelo=updated.modelo,
            ano=updated.ano,
            cor=updated.cor,
            user_id=updated.user_id,
            is_active=updated.is_active,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )