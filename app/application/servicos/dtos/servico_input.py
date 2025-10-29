
from dataclasses import dataclass
from typing import Optional
from decimal import Decimal

@dataclass
class ServicoCreateInput:
	nome_servico: str
	descricao_servico: str
	preco_servico: Decimal
	prazo_servico: int  # dias úteis
	user_id: Optional[str] = None
	is_active: bool = True


@dataclass
class ServicoUpdateInput:
	nome_servico: Optional[str] = None
	descricao_servico: Optional[str] = None
	preco_servico: Optional[Decimal] = None
	prazo_servico: Optional[int] = None
	is_active: Optional[bool] = None
