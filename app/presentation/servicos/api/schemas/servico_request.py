from typing import Optional

from pydantic import BaseModel, field_validator

from app.application.servicos.dtos import ServicoCreateInput, ServicoUpdateInput



class ServicoCreateSchema(BaseModel):
	nome_servico: str
	descricao_servico: str
	preco_servico: float
	prazo_servico: int
	user_id: Optional[str] = None
	is_active: bool = True
	cpf_cnpj_cliente: Optional[str] = None

	@field_validator("nome_servico", "descricao_servico")
	@classmethod
	def validate_not_empty(cls, v: str) -> str:
		if not v or len(v.strip()) == 0:
			raise ValueError("Campo não pode ser vazio")
		return v.strip()

	@field_validator("preco_servico")
	@classmethod
	def validate_preco(cls, v: float) -> float:
		if v < 0:
			raise ValueError("Preço não pode ser negativo")
		return v

	@field_validator("prazo_servico")
	@classmethod
	def validate_prazo(cls, v: int) -> int:
		# Exemplo: prazo entre 1 e 15 dias úteis
		if v < 1 or v > 15:
			raise ValueError("Prazo do serviço deve estar entre 1 e 15 dias úteis")
		return v

	@field_validator("cpf_cnpj_cliente")
	@classmethod
	def validate_cpf_cnpj(cls, v: Optional[str]) -> Optional[str]:
		if v is not None and len(v.strip()) == 0:
			raise ValueError("CPF/CNPJ não pode ser vazio")
		return v.strip() if v else None

	def to_dto(self) -> ServicoCreateInput:
		from decimal import Decimal
		return ServicoCreateInput(
			nome_servico=self.nome_servico,
			descricao_servico=self.descricao_servico,
			preco_servico=Decimal(str(self.preco_servico)),
			prazo_servico=self.prazo_servico,
			user_id=self.user_id,
			is_active=self.is_active,
		)



class ServicoUpdateSchema(BaseModel):
	nome_servico: Optional[str] = None
	descricao_servico: Optional[str] = None
	preco_servico: Optional[float] = None
	prazo_servico: Optional[int] = None
	is_active: Optional[bool] = None

	@field_validator("nome_servico", "descricao_servico")
	@classmethod
	def validate_not_empty(cls, v: Optional[str]) -> Optional[str]:
		if v is not None and len(v.strip()) == 0:
			raise ValueError("Campo não pode ser vazio")
		return v.strip() if v else None

	@field_validator("preco_servico")
	@classmethod
	def validate_preco(cls, v: Optional[float]) -> Optional[float]:
		if v is not None and v < 0:
			raise ValueError("Preço não pode ser negativo")
		return v

	@field_validator("prazo_servico")
	@classmethod
	def validate_prazo(cls, v: Optional[int]) -> Optional[int]:
		if v is not None and (v < 1 or v > 15):
			raise ValueError("Prazo do serviço deve estar entre 1 e 15 dias úteis")
		return v

	def to_dto(self) -> ServicoUpdateInput:
		from decimal import Decimal
		return ServicoUpdateInput(
			nome_servico=self.nome_servico,
			descricao_servico=self.descricao_servico,
			preco_servico=Decimal(str(self.preco_servico)) if self.preco_servico is not None else None,
			prazo_servico=self.prazo_servico,
			is_active=self.is_active,
		)
