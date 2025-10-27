import uuid

from app.application.veiculos.dtos import VeiculoCreateInput, VeiculoOutput
from app.domain.users.exceptions.exceptions import UserNotFoundError
from app.domain.users.repositories.user_repository import UserRepository
from app.domain.users.value_objects.cpf_cnpj import CpfCnpj
from app.domain.veiculos.entities.veiculos_entity import VeiculoEntity
from app.domain.veiculos.exceptions.exceptions import VeiculoAlreadyExistsError
from app.domain.veiculos.repositories.veiculos_repository import VeiculoRepository
from app.domain.veiculos.value_objects.placa import Placa


class VeiculoCreateUseCase:
    def __init__(self, repo: VeiculoRepository, user_repo: UserRepository):
        self.repo = repo
        self.user_repo = user_repo

    def execute(self, data: VeiculoCreateInput, cpf_cnpj_cliente: str | None = None) -> VeiculoOutput:
        existing = self.repo.read_by_placa(Placa(data.placa))
        if existing:
            raise VeiculoAlreadyExistsError("Vehicle with this plate already exists.")
        
        user_id = None
        if cpf_cnpj_cliente:
            cpf_cnpj = CpfCnpj(cpf_cnpj_cliente)
            user = self.user_repo.read_by_cpf_cnpj(cpf_cnpj.value)
            if not user:
                raise UserNotFoundError("User with provided CPF/CNPJ not found.")
            user_id = user.id 

        veiculo = VeiculoEntity(
            id=str(uuid.uuid4()),
            placa=Placa(data.placa),
            marca=data.marca,
            modelo=data.modelo,
            ano=data.ano,
            cor=data.cor,
            user_id=user_id,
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