from app.application.veiculos.dtos import VeiculoOutput
from app.domain.veiculos.repositories.veiculos_repository import VeiculoRepository


class VeiculoReadAllUseCase:
    def __init__(self, repo: VeiculoRepository):
        self.repo = repo

    def execute(self) -> list[VeiculoOutput]:
        veiculos = self.repo.read_all()

        return [
            VeiculoOutput(
                id=v.id,
                placa=str(v.placa),
                marca=v.marca,
                modelo=v.modelo,
                ano=v.ano,
                cor=v.cor,
                user_id=v.user_id,
                is_active=v.is_active,
                created_at=v.created_at,
                updated_at=v.updated_at,
            )
            for v in veiculos
        ]