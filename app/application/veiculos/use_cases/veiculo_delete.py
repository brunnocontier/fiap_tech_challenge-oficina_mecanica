from app.domain.veiculos.exceptions.exceptions import VeiculoNotFoundError
from app.domain.veiculos.repositories.veiculos_repository import VeiculoRepository


class VeiculoDeleteUseCase:
    def __init__(self, repo: VeiculoRepository):
        self.repo = repo

    def execute(self, veiculo_id: str) -> None:
        veiculo = self.repo.read_by_id(veiculo_id)

        if not veiculo:
            raise VeiculoNotFoundError("Vehicle not found.")

        self.repo.delete(veiculo_id)