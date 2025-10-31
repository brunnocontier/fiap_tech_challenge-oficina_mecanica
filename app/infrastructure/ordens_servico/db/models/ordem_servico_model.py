import uuid
from sqlalchemy import Column, DateTime, String, Text, Numeric, Integer, ForeignKey, func
from sqlalchemy.orm import relationship

from app.core.db.db_config import Base


class OrdemServicoModel(Base):
    __tablename__ = "ordens_servico"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    numero_ordem = Column(String(50), unique=True, nullable=False)
    cliente_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    cliente_nome = Column(String(255), nullable=False)
    veiculo_id = Column(String(36), nullable=True)  # Pode ser NULL se não houver veículo associado
    status = Column(String(50), nullable=False, default="RECEBIDA")
    data_abertura = Column(DateTime, nullable=False, default=func.now())
    data_conclusao = Column(DateTime, nullable=True)
    data_prevista = Column(DateTime, nullable=True)
    descricao_problema = Column(Text, nullable=False)
    observacoes = Column(Text, nullable=True)
    valor_servicos = Column(Numeric(10, 2), nullable=False, default=0.00)
    valor_pecas = Column(Numeric(10, 2), nullable=False, default=0.00)
    valor_total = Column(Numeric(10, 2), nullable=False, default=0.00)
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())

    # Relacionamentos
    servicos = relationship("ServicoOrdemServicoModel", back_populates="ordem_servico", cascade="all, delete-orphan")
    itens_estoque = relationship("ItemOrdemServicoModel", back_populates="ordem_servico", cascade="all, delete-orphan")


class ServicoOrdemServicoModel(Base):
    __tablename__ = "servicos_ordem_servico"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    ordem_servico_id = Column(String(36), ForeignKey("ordens_servico.id"), nullable=False)
    servico_id = Column(String(36), nullable=False)
    nome_servico = Column(String(255), nullable=False)
    descricao_servico = Column(Text, nullable=False)
    preco_servico = Column(Numeric(10, 2), nullable=False)
    prazo_servico = Column(Integer, nullable=False)  # dias úteis
    created_at = Column(DateTime, nullable=False, default=func.now())

    # Relacionamento
    ordem_servico = relationship("OrdemServicoModel", back_populates="servicos")


class ItemOrdemServicoModel(Base):
    __tablename__ = "itens_ordem_servico"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    ordem_servico_id = Column(String(36), ForeignKey("ordens_servico.id"), nullable=False)
    estoque_id = Column(String(36), nullable=False)
    codigo_produto = Column(String(100), nullable=False)
    nome_produto = Column(String(255), nullable=False)
    quantidade = Column(Integer, nullable=False)
    preco_unitario = Column(Numeric(10, 2), nullable=False)
    preco_total = Column(Numeric(10, 2), nullable=False)
    created_at = Column(DateTime, nullable=False, default=func.now())

    # Relacionamento
    ordem_servico = relationship("OrdemServicoModel", back_populates="itens_estoque")