from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional
from uuid import UUID

from app.domain.ordens_servico.entities.ordem_servico_entity import StatusOrdemServico


@dataclass
class ItemOrdemServicoInput:
    estoque_id: str  # UUID como string
    quantidade: int


@dataclass
class ServicoOrdemServicoInput:
    servico_id: str


@dataclass
class CriarOrdemServicoInput:
    cliente_id: str
    descricao_problema: str
    veiculo_id: Optional[str] = None
    observacoes: Optional[str] = None
    servicos: List[ServicoOrdemServicoInput] = None
    itens_estoque: List[ItemOrdemServicoInput] = None

    def __post_init__(self):
        if self.servicos is None:
            self.servicos = []
        if self.itens_estoque is None:
            self.itens_estoque = []


@dataclass
class AtualizarOrdemServicoInput:
    descricao_problema: Optional[str] = None
    observacoes: Optional[str] = None
    status: Optional[str] = None  # StatusOrdemServico como string
    data_prevista: Optional[datetime] = None


@dataclass
class AdicionarItemEstoqueInput:
    ordem_id: str  # UUID como string
    estoque_id: str  # UUID como string
    quantidade: int


@dataclass
class AdicionarServicoInput:
    ordem_id: str  # UUID como string
    servico_id: str