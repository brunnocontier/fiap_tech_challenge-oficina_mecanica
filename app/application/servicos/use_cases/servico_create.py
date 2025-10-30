import uuid

from app.application.servicos.dtos import ServicoCreateInput, ServicoOutput
from app.domain.servicos.exceptions.exceptions import ServicoAlreadyExistsError, UserNotFoundError
from app.domain.servicos.repositories.servicos_repository import ServicoRepository
from app.domain.servicos.entities.servicos_entity import ServicoEntity
from app.domain.users.repositories.user_repository import UserRepository
from app.domain.users.value_objects.cpf_cnpj import CpfCnpj


class ServicoCreateUseCase:
	def __init__(self, repo: ServicoRepository, user_repo: UserRepository):
		self.repo = repo
		self.user_repo = user_repo

	def execute(self, data: ServicoCreateInput, cpf_cnpj_cliente: str | None = None) -> ServicoOutput:
		existing = self.repo.read_by_id(data.id)
		if existing:
			raise ServicoAlreadyExistsError("Service with this code already exists.")

		user_id = None
		if cpf_cnpj_cliente:
			cpf_cnpj = CpfCnpj(cpf_cnpj_cliente)
			user = self.user_repo.read_by_cpf_cnpj(cpf_cnpj.value)
			if not user:
				raise UserNotFoundError("User with provided CPF/CNPJ not found.")
			user_id = user.id

		servico = ServicoEntity(
			id=str(uuid.uuid4()),
			nome_servico=data.nome_servico,
			descricao_servico=data.descricao_servico,
			preco_servico=data.preco_servico,
			prazo_servico=data.prazo_servico,
			user_id=user_id,
			is_active=True,
		)

		created = self.repo.create(servico)

		return ServicoOutput(
			id=created.id,
			nome_servico=created.nome_servico,
			descricao_servico=created.descricao_servico,
			preco_servico=created.preco_servico,
			prazo_servico=created.prazo_servico,
			user_id=created.user_id,
			is_active=created.is_active,
			created_at=created.created_at,
			updated_at=created.updated_at,
		)
