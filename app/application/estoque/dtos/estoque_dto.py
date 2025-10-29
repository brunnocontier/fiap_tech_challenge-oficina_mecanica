from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import List, Optional
from uuid import UUID
from app.domain.estoque.entities.estoque_entity import EstoqueEntity

# Input classes (for API requests)
@dataclass
class EstoqueCreateInput:
    codigo: str
    nome: str
    descricao: str
    categoria: str
    preco_unitario: Decimal
    quantidade_disponivel: int
    quantidade_minima: int
    unidade_medida: str
    fornecedor: Optional[str] = None

@dataclass
class EstoqueUpdateInput:
    nome: Optional[str] = None
    descricao: Optional[str] = None
    categoria: Optional[str] = None
    preco_unitario: Optional[Decimal] = None
    quantidade_minima: Optional[int] = None
    unidade_medida: Optional[str] = None
    fornecedor: Optional[str] = None
    ativo: Optional[bool] = None

@dataclass
class EstoqueMovimentacaoInput:
    quantidade: int
    tipo: str  # 'entrada' ou 'saida'
    observacao: Optional[str] = None

@dataclass
class EstoqueAtualizarPrecoInput:
    preco_unitario: Decimal

@dataclass
class EstoqueFiltroInput:
    codigo: Optional[str] = None
    nome: Optional[str] = None
    categoria: Optional[str] = None
    fornecedor: Optional[str] = None

# Output classes (for API responses)
@dataclass
class EstoqueOutput:
    id: str
    codigo: str
    nome: str
    descricao: str
    categoria: str
    preco_unitario: Decimal
    quantidade_disponivel: int
    quantidade_minima: int
    unidade_medida: str
    fornecedor: Optional[str] = None
    data_ultima_movimentacao: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    ativo: bool = True

    @classmethod
    def from_entity(cls, entity: EstoqueEntity) -> 'EstoqueOutput':
        return cls(
            id=str(entity.id),
            codigo=str(entity.codigo),
            nome=entity.nome,
            descricao=entity.descricao,
            categoria=entity.categoria,
            preco_unitario=entity.preco_unitario,
            quantidade_disponivel=entity.quantidade_disponivel,
            quantidade_minima=entity.quantidade_minima,
            unidade_medida=entity.unidade_medida,
            fornecedor=entity.fornecedor,
            data_ultima_movimentacao=entity.data_ultima_movimentacao,
            ativo=entity.ativo,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
        )

@dataclass
class EstoqueResumoOutput:
    id: str
    codigo: str
    nome: str
    categoria: str
    quantidade_disponivel: int
    quantidade_minima: int
    preco_unitario: Decimal
    estoque_baixo: bool

@dataclass
class EstoqueMovimentacaoOutput:
    success: bool
    message: str
    estoque_atual: int
    estoque_anterior: int

@dataclass
class EstoqueListaOutput:
    items: List[EstoqueOutput]
    total: int
    page: int
    per_page: int
    total_pages: int

@dataclass
class EstoqueBaixoOutput:
    items: List[EstoqueResumoOutput]
    total_items_baixo: int

# Internal transfer classes (renamed without DTO suffix)
@dataclass
class EstoqueCreate:
    codigo: str
    nome: str
    descricao: str
    categoria: str
    preco_unitario: Decimal
    quantidade_disponivel: int
    quantidade_minima: int
    unidade_medida: str
    fornecedor: Optional[str] = None

@dataclass
class EstoqueUpdate:
    nome: Optional[str] = None
    descricao: Optional[str] = None
    categoria: Optional[str] = None
    preco_unitario: Optional[Decimal] = None
    quantidade_minima: Optional[int] = None
    unidade_medida: Optional[str] = None
    fornecedor: Optional[str] = None
    ativo: Optional[bool] = None

@dataclass
class EstoqueResponse:
    id: UUID
    codigo: str
    nome: str
    descricao: str
    categoria: str
    preco_unitario: Decimal
    quantidade_disponivel: int
    quantidade_minima: int
    unidade_medida: str
    fornecedor: Optional[str] = None
    data_ultima_movimentacao: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    ativo: bool = True

    @classmethod
    def from_entity(cls, entity: EstoqueEntity) -> 'EstoqueResponse':
        return cls(
            id=entity.id,
            codigo=str(entity.codigo),
            nome=entity.nome,
            descricao=entity.descricao,
            categoria=entity.categoria,
            preco_unitario=entity.preco_unitario,
            quantidade_disponivel=entity.quantidade_disponivel,
            quantidade_minima=entity.quantidade_minima,
            unidade_medida=entity.unidade_medida,
            fornecedor=entity.fornecedor,
            data_ultima_movimentacao=entity.data_ultima_movimentacao,
            ativo=entity.ativo,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
        )

@dataclass
class MovimentacaoEstoque:
    tipo: str
    quantidade: int
    observacao: Optional[str] = None

@dataclass
class EstoqueList:
    items: List[EstoqueResponse]
    total: int
    page: int
    size: int
    pages: int

@dataclass
class EstoqueBaixoAlert:
    id: UUID
    codigo: str
    nome: str
    categoria: str
    quantidade_disponivel: int
    quantidade_minima: int
    diferenca: int

    @classmethod
    def from_entity(cls, entity: EstoqueEntity) -> 'EstoqueBaixoAlert':
        return cls(
            id=entity.id,
            codigo=str(entity.codigo),
            nome=entity.nome,
            categoria=entity.categoria,
            quantidade_disponivel=entity.quantidade_disponivel,
            quantidade_minima=entity.quantidade_minima,
            diferenca=entity.quantidade_minima - entity.quantidade_disponivel,
        )

__all__ = [
    # Input classes
    "EstoqueCreateInput",
    "EstoqueUpdateInput", 
    "EstoqueMovimentacaoInput",
    "EstoqueAtualizarPrecoInput",
    "EstoqueFiltroInput",
    # Output classes
    "EstoqueOutput",
    "EstoqueResumoOutput",
    "EstoqueMovimentacaoOutput",
    "EstoqueListaOutput",
    "EstoqueBaixoOutput",
    # Internal transfer classes
    "EstoqueCreate",
    "EstoqueUpdate",
    "EstoqueResponse",
    "MovimentacaoEstoque",
    "EstoqueList",
    "EstoqueBaixoAlert",
]