from app.application.servicos.dtos import ServicoOutput, ServicoUpdateInput
from app.domain.servicos.exceptions.exceptions import ServicoNotFoundError
from app.domain.servicos.repositories.servicos_repository import ServicoRepository


class ServicoUpdateUseCase:
	def __init__(self, repo: ServicoRepository):
		self.repo = repo

	def execute(self, data: ServicoUpdateInput) -> ServicoOutput:
		servico = self.repo.read_by_id(data.id)

		if not servico:
			raise ServicoNotFoundError(f"Service with code {id} not found.")

		# Atualizar apenas campos fornecidos
		if data.nome_servico:
			servico.nome_servico = data.nome_servico
		if data.descricao_servico:
			servico.descricao_servico = data.descricao_servico
		if data.preco_servico:
			servico.preco_servico = data.preco_servico
		if data.prazo_servico:
			servico.prazo_servico = data.prazo_servico

		# Persistir alterações
		updated = self.repo.update(servico)

		return ServicoOutput(
			id=updated.id,
			nome_servico=updated.nome_servico,
			descricao_servico=updated.descricao_servico,
			preco_servico=updated.preco_servico,
			prazo_servico=updated.prazo_servico,
			user_id=updated.user_id,
			is_active=updated.is_active,
			created_at=updated.created_at,
			updated_at=updated.updated_at,
		)
