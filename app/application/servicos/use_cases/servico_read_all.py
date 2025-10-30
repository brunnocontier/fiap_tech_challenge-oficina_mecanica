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
				nome_servico=s.nome_servico,
                descricao_servico=s.descricao_servico,
				preco_servico=s.preco_servico,
                prazo_servico=s.prazo_servico,
				user_id=s.user_id,
				is_active=s.is_active,
				created_at=s.created_at,
				updated_at=s.updated_at,
			)
			for s in servicos
		]
