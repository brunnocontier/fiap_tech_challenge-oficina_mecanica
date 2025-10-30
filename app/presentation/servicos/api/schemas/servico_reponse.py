from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from app.application.servicos.dtos import ServicoOutput


class ServicoSchema(BaseModel):
	id: str
	nome_servico: str
	descricao_servico: str
	preco_servico: float
	prazo_servico: int
	user_id: Optional[str] = None
	is_active: bool
	created_at: Optional[datetime] = None
	updated_at: Optional[datetime] = None

	@classmethod
	def from_dto(cls, dto: ServicoOutput) -> "ServicoSchema":
		return cls(
			id=dto.id,
			nome_servico=dto.nome_servico,
			descricao_servico=dto.descricao_servico,
			preco_servico=float(dto.preco_servico),
			prazo_servico=dto.prazo_servico,
			user_id=dto.user_id,
			is_active=dto.is_active,
			created_at=dto.created_at,
			updated_at=dto.updated_at,
		)
