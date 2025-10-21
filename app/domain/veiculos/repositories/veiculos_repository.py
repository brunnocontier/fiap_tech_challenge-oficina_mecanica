from typing import Protocol, runtime_checkable
from app.domain.veiculos.entities.veiculos_entity import Veiculo
from app.domain.veiculos.value_objects.placa import Placa

@runtime_checkable
class VeiculoRepository(Protocol):
    """Porta para o repositório de veículos."""

    def create(self, veiculo: Veiculo) -> Veiculo:
        ...

    def read_by_id(self, veiculo_id: str) -> Veiculo | None:
        ...

    def read_by_placa(self, placa: Placa) -> Veiculo | None:
        ...

    def read_all(self) -> list[Veiculo]:
        ...

    def update(self, veiculo: Veiculo) -> Veiculo:
        ...

    def delete(self, veiculo_id: str) -> None:
        ...