from app.application.servicos.dtos import ServicoOutput
from app.domain.servicos.repositories.servicos_repository import ServicoRepository


class ServicoReadAllUseCase:
	def __init__(self, repo: ServicoRepository):
		self.repo = repo

	def execute(self) -> list[ServicoOutput]:
		servicos = self.repo.read_all()

		return [
			ServicoOutput(
				id=s.id,
				codigo=s.codigo,
				nome=s.nome,
				descricao=s.descricao,
				preco=s.preco,
				user_id=s.user_id,
				is_active=s.is_active,
				created_at=s.created_at,
				updated_at=s.updated_at,
			)
			for s in servicos
		]
