from app.application.servicos.dtos import ServicoOutput
from app.domain.servicos.exceptions.exceptions import ServicoNotFoundError
from app.domain.servicos.repositories.servicos_repository import ServicoRepository


class ServicoReadByIdUseCase:
	def __init__(self, repo: ServicoRepository):
		self.repo = repo

	def execute(self, servico_id: str) -> ServicoOutput:
		servico = self.repo.read_by_id(servico_id)

		if not servico:
			raise ServicoNotFoundError("Service not found.")

		return ServicoOutput(
			id=servico.id,
			codigo=servico.codigo,
			nome=servico.nome,
			descricao=servico.descricao,
			preco=servico.preco,
			user_id=servico.user_id,
			is_active=servico.is_active,
			created_at=servico.created_at,
			updated_at=servico.updated_at,
		)
