from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import List, Optional


@dataclass
class ItemOrdemServicoOutput:
    estoque_id: str
    codigo_produto: str
    nome_produto: str
    quantidade: int
    preco_unitario: str  # Decimal como string
    preco_total: str     # Decimal como string


@dataclass
class ServicoOrdemServicoOutput:
    servico_id: str
    nome_servico: str
    descricao_servico: str
    preco_servico: str  # Decimal como string
    prazo_servico: int


@dataclass
class OrdemServicoOutput:
    id: str
    numero_ordem: str
    cliente_id: str
    cliente_nome: str
    veiculo_id: Optional[str]
    status: str
    data_abertura: datetime
    data_conclusao: Optional[datetime]
    data_prevista: Optional[datetime]
    descricao_problema: str
    observacoes: Optional[str]
    servicos: List[ServicoOrdemServicoOutput]
    itens_estoque: List[ItemOrdemServicoOutput]
    valor_servicos: str  # Decimal como string
    valor_pecas: str     # Decimal como string
    valor_total: str     # Decimal como string
    created_at: datetime
    updated_at: datetime


@dataclass
class OrdemServicoResumoOutput:
    id: str
    numero_ordem: str
    cliente_nome: str
    status: str
    data_abertura: datetime
    data_prevista: Optional[datetime]
    valor_total: str  # Decimal como string