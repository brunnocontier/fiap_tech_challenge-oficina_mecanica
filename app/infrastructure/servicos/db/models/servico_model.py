from sqlalchemy import Column, String, Boolean, DateTime, Integer, Numeric
from sqlalchemy.sql import func

from app.core.db.db_config import Base

class ServicoModel(Base):
	__tablename__ = "servicos"

	id = Column(String(36), primary_key=True, default=func.uuid_generate_v4())
	nome_servico = Column(String, nullable=False)
	descricao_servico = Column(String, nullable=False)
	preco_servico = Column(Numeric(10, 2), nullable=False)
	prazo_servico = Column(Integer, nullable=False)  # dias úteis
	is_active = Column(Boolean, default=True)
	created_at = Column(DateTime, server_default=func.now(), nullable=False)
	updated_at = Column(DateTime, onupdate=func.now())
