from sqlalchemy import Column, String, Integer, Boolean, DateTime, Numeric, func
from uuid import uuid4

from app.core.db.db_config import Base


class EstoqueModel(Base):
    __tablename__ = "estoque"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid4()))
    codigo = Column(String(50), unique=True, nullable=False)
    nome = Column(String(200), nullable=False)
    descricao = Column(String(500), nullable=False)
    categoria = Column(String(100), nullable=False)
    preco_unitario = Column(Numeric(10, 2), nullable=False)
    quantidade_disponivel = Column(Integer, nullable=False, default=0)
    quantidade_minima = Column(Integer, nullable=False, default=0)
    unidade_medida = Column(String(20), nullable=False)
    fornecedor = Column(String(200), nullable=True)
    data_ultima_movimentacao = Column(DateTime, nullable=True)
    ativo = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, onupdate=func.now())