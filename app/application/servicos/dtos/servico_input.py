
from dataclasses import dataclass
from typing import Optional
from decimal import Decimal
from uuid import UUID


@dataclass
class ServicoCreateInput:
	nome_servico: str
	descricao_servico: str
	preco_servico: Decimal
	prazo_servico: int  # dias úteis
	is_active: bool = True


@dataclass
class ServicoUpdateInput:
	nome_servico: Optional[str] = None
	descricao_servico: Optional[str] = None
	preco_servico: Optional[Decimal] = None
	prazo_servico: Optional[int] = None
	is_active: Optional[bool] = None
