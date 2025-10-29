from typing import List

from app.application.veiculos.dtos import VeiculoOutput
from app.domain.users.exceptions.exceptions import UserNotFoundError
from app.domain.users.repositories.user_repository import UserRepository
from app.domain.users.value_objects.cpf_cnpj import CpfCnpj
from app.domain.veiculos.repositories.veiculos_repository import VeiculoRepository


class VeiculoReadByProprietarioUseCase:
    def __init__(self, repo: VeiculoRepository, user_repo: UserRepository):
        self.repo = repo
        self.user_repo = user_repo

    def execute(self, cpf_cnpj: str) -> List[VeiculoOutput]:
        # Valida e normaliza CPF/CNPJ
        cpf_cnpj_vo = CpfCnpj(cpf_cnpj)
        cpf_normalizado = cpf_cnpj_vo.value
        
        # Busca usuário pelo CPF/CNPJ
        user = self.user_repo.read_by_cpf_cnpj(cpf_normalizado)

        if not user:
            raise UserNotFoundError(f"Cliente com CPF/CNPJ {cpf_cnpj} não encontrado")

        # Busca veículos do proprietário
        veiculos = self.repo.read_by_user_id(user.id)
        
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
                updated_at=v.updated_at
            )
            for v in veiculos
        ]