from typing import Optional
from uuid import UUID
from decimal import Decimal

from app.domain.servicos.entities.servicos_entity import ServicoEntity
from app.infrastructure.servicos.db.models.servico_model import ServicoModel


def to_entity(model: Optional[ServicoModel]) -> Optional[ServicoEntity]:
	"""Converte ORM Model para Entity de domínio."""
	if not model:
		return None

	return ServicoEntity(
		id=UUID(model.id) if model.id else None,
		nome_servico=model.nome_servico,
		descricao_servico=model.descricao_servico,
		preco_servico=Decimal(model.preco_servico),
		prazo_servico=model.prazo_servico,
		user_id=model.user_id,
		is_active=model.is_active,
		created_at=model.created_at,
		updated_at=model.updated_at,
	)


def to_model(entity: ServicoEntity) -> ServicoModel:
	"""Converte Entity para Model."""
	return ServicoModel(
		id=str(entity.id),
		nome_servico=entity.nome_servico,
		descricao_servico=entity.descricao_servico,
		preco_servico=entity.preco_servico,
		prazo_servico=entity.prazo_servico,
		user_id=entity.user_id,
		is_active=entity.is_active,
		created_at=entity.created_at,
		updated_at=entity.updated_at,
	)
