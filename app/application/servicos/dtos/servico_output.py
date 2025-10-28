from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from decimal import Decimal

@dataclass
class ServicoOutput:
	id: str
	nome_servico: str
	descricao_servico: str
	preco_servico: Decimal
	prazo_servico: int  # dias úteis
	is_active: bool = True
	created_at: Optional[datetime] = None
	updated_at: Optional[datetime] = None
