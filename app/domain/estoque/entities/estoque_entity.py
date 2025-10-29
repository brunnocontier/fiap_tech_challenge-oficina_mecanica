from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from typing import Optional
from uuid import UUID, uuid4
 
from app.domain.estoque.value_objects.codigo_produto import CodigoProduto

@dataclass
class EstoqueEntity:
    id: UUID
    codigo: CodigoProduto
    nome: str
    descricao: str
    categoria: str
    preco_unitario: Decimal
    quantidade_disponivel: int
    quantidade_minima: int
    unidade_medida: str
    created_at: datetime
    updated_at: datetime
    fornecedor: Optional[str] = None
    data_ultima_movimentacao: Optional[datetime] = None
    ativo: bool = True

    @classmethod
    def create(
        cls,
        codigo: str,
        nome: str,
        descricao: str,
        categoria: str,
        preco_unitario: Decimal,
        quantidade_disponivel: int,
        quantidade_minima: int,
        unidade_medida: str,
        fornecedor: Optional[str] = None,
    ) -> "EstoqueEntity":
        now = datetime.now(timezone.utc)
        return cls(
            id=uuid4(),
            codigo=CodigoProduto(codigo),
            nome=nome,
            descricao=descricao,
            categoria=categoria,
            preco_unitario=preco_unitario,
            quantidade_disponivel=quantidade_disponivel,
            quantidade_minima=quantidade_minima,
            unidade_medida=unidade_medida,
            created_at=now,
            updated_at=now,
            fornecedor=fornecedor,
            data_ultima_movimentacao=now,
            ativo=True,
        )

    def adicionar_estoque(self, quantidade: int) -> None:
        """Adiciona quantidade ao estoque"""
        if quantidade <= 0:
            raise ValueError("Quantidade deve ser positiva")
        
        self.quantidade_disponivel += quantidade
        self.data_ultima_movimentacao = datetime.now(timezone.utc)
        self.updated_at = datetime.now(timezone.utc)

    def remover_estoque(self, quantidade: int) -> None:
        """Remove quantidade do estoque"""
        if quantidade <= 0:
            raise ValueError("Quantidade deve ser positiva")
        
        if self.quantidade_disponivel < quantidade:
            raise ValueError("Estoque insuficiente")
        
        self.quantidade_disponivel -= quantidade
        self.data_ultima_movimentacao = datetime.now(timezone.utc)
        self.updated_at = datetime.now(timezone.utc)

    def is_estoque_baixo(self) -> bool:
        """Verifica se o estoque está abaixo do mínimo"""
        return self.quantidade_disponivel <= self.quantidade_minima

    def atualizar_preco(self, novo_preco: Decimal) -> None:
        """Atualiza o preço unitário"""
        if novo_preco <= 0:
            raise ValueError("Preço deve ser positivo")
        
        self.preco_unitario = novo_preco
        self.updated_at = datetime.now(timezone.utc)

    def atualizar_informacoes(
        self,
        nome: Optional[str] = None,
        descricao: Optional[str] = None,
        categoria: Optional[str] = None,
        quantidade_minima: Optional[int] = None,
        unidade_medida: Optional[str] = None,
        fornecedor: Optional[str] = None,
    ) -> None:
        """Atualiza informações básicas do item"""
        if nome is not None:
            self.nome = nome
        if descricao is not None:
            self.descricao = descricao
        if categoria is not None:
            self.categoria = categoria
        if quantidade_minima is not None:
            if quantidade_minima <= 0:
                raise ValueError("Quantidade mínima deve ser positiva")
            self.quantidade_minima = quantidade_minima
        if unidade_medida is not None:
            self.unidade_medida = unidade_medida
        if fornecedor is not None:
            self.fornecedor = fornecedor
        
        self.updated_at = datetime.now(timezone.utc)