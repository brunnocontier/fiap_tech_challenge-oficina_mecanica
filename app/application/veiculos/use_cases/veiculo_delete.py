from app.domain.veiculos.exceptions.exceptions import VeiculoNotFoundError
from app.domain.veiculos.repositories.veiculos_repository import VeiculoRepository
from app.domain.veiculos.value_objects.placa import Placa


class VeiculoDeleteUseCase:
    def __init__(self, repo: VeiculoRepository):
        self.repo = repo

    def execute(self, placa: str) -> None:
        veiculo = self.repo.read_by_placa(Placa(placa))

        if not veiculo:
            raise VeiculoNotFoundError(f"Vehicle with plate {placa} not found.")

        self.repo.delete(veiculo.id)