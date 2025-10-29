from app.domain.servicos.exceptions.exceptions import ServicoNotFoundError
from app.domain.servicos.repositories.servicos_repository import ServicoRepository


class ServicoDeleteUseCase:
	def __init__(self, repo: ServicoRepository):
		self.repo = repo

	def execute(self, codigo: str) -> None:
		servico = self.repo.read_by_codigo(codigo)

		if not servico:
			raise ServicoNotFoundError(f"Service with code {codigo} not found.")

		self.repo.delete(servico.id)
