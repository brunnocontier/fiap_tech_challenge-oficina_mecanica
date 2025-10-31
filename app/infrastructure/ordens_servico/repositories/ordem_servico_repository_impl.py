from typing import List, Optional
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.domain.ordens_servico.entities.ordem_servico_entity import OrdemServicoEntity, StatusOrdemServico
from app.domain.ordens_servico.repositories.ordem_servico_repository import OrdemServicoRepository as OrdemServicoRepositoryInterface
from app.infrastructure.ordens_servico.db.models.ordem_servico_model import OrdemServicoModel
from app.infrastructure.ordens_servico.mappers.ordem_servico_mapper import to_entity, to_model


class OrdemServicoRepository(OrdemServicoRepositoryInterface):

    def __init__(self, session: Session):
        self.session = session

    def create(self, ordem: OrdemServicoEntity) -> OrdemServicoEntity:
        """Cria uma nova ordem de serviço no banco de dados"""
        ordem_model = to_model(ordem)
        self.session.add(ordem_model)
        self.session.commit()
        self.session.refresh(ordem_model)
        return to_entity(ordem_model)

    def read_by_id(self, ordem_id: UUID) -> Optional[OrdemServicoEntity]:
        """Busca ordem de serviço por ID"""
        stmt = (
            select(OrdemServicoModel)
            .options(
                selectinload(OrdemServicoModel.servicos),
                selectinload(OrdemServicoModel.itens_estoque)
            )
            .where(OrdemServicoModel.id == str(ordem_id))
        )
        
        result = self.session.execute(stmt).scalar()
        return to_entity(result)

    def read_by_numero(self, numero_ordem: str) -> Optional[OrdemServicoEntity]:
        """Busca ordem de serviço por número"""
        stmt = (
            select(OrdemServicoModel)
            .options(
                selectinload(OrdemServicoModel.servicos),
                selectinload(OrdemServicoModel.itens_estoque)
            )
            .where(OrdemServicoModel.numero_ordem == numero_ordem)
        )
        
        result = self.session.execute(stmt).scalar()
        return to_entity(result)

    def read_by_cliente_id(self, cliente_id: str) -> List[OrdemServicoEntity]:
        """Busca ordens de serviço por cliente"""
        stmt = (
            select(OrdemServicoModel)
            .options(
                selectinload(OrdemServicoModel.servicos),
                selectinload(OrdemServicoModel.itens_estoque)
            )
            .where(OrdemServicoModel.cliente_id == cliente_id)
            .order_by(OrdemServicoModel.data_abertura.desc())
        )
        
        results = self.session.execute(stmt).scalars().all()
        return [to_entity(model) for model in results if model]

    def read_by_status(self, status: StatusOrdemServico) -> List[OrdemServicoEntity]:
        """Busca ordens de serviço por status"""
        stmt = (
            select(OrdemServicoModel)
            .options(
                selectinload(OrdemServicoModel.servicos),
                selectinload(OrdemServicoModel.itens_estoque)
            )
            .where(OrdemServicoModel.status == status.value)
            .order_by(OrdemServicoModel.data_abertura.desc())
        )
        
        results = self.session.execute(stmt).scalars().all()
        return [to_entity(model) for model in results if model]

    def read_all(self, limit: int = 100, offset: int = 0) -> List[OrdemServicoEntity]:
        """Lista todas as ordens de serviço com paginação"""
        stmt = (
            select(OrdemServicoModel)
            .options(
                selectinload(OrdemServicoModel.servicos),
                selectinload(OrdemServicoModel.itens_estoque)
            )
            .order_by(OrdemServicoModel.data_abertura.desc())
            .offset(offset)
            .limit(limit)
        )
        
        results = self.session.execute(stmt).scalars().all()
        return [to_entity(model) for model in results if model]

    def update(self, ordem: OrdemServicoEntity) -> OrdemServicoEntity:
        """Atualiza uma ordem de serviço existente"""
        # Buscar o modelo existente
        stmt = select(OrdemServicoModel).where(OrdemServicoModel.id == str(ordem.id))
        existing_model = self.session.execute(stmt).scalar()
        
        if not existing_model:
            raise ValueError(f"Ordem de serviço com ID {ordem.id} não encontrada")

        # Atualizar campos básicos
        existing_model.cliente_id = ordem.cliente_id
        existing_model.cliente_nome = ordem.cliente_nome
        existing_model.veiculo_id = ordem.veiculo_id
        existing_model.status = ordem.status.value
        existing_model.data_conclusao = ordem.data_conclusao
        existing_model.data_prevista = ordem.data_prevista
        existing_model.descricao_problema = ordem.descricao_problema
        existing_model.observacoes = ordem.observacoes
        existing_model.valor_servicos = ordem.valor_servicos
        existing_model.valor_pecas = ordem.valor_pecas
        existing_model.valor_total = ordem.valor_total
        existing_model.updated_at = ordem.updated_at

        # Para atualização completa de serviços e itens, seria necessário
        # implementar lógica mais complexa de comparação
        # Por simplicidade, vamos apenas fazer commit dos campos básicos
        
        self.session.commit()
        self.session.refresh(existing_model)
        return to_entity(existing_model)

    def delete(self, ordem_id: UUID) -> bool:
        """Remove uma ordem de serviço"""
        stmt = select(OrdemServicoModel).where(OrdemServicoModel.id == str(ordem_id))
        ordem_model = self.session.execute(stmt).scalar()
        
        if not ordem_model:
            return False
        
        self.session.delete(ordem_model)
        self.session.commit()
        return True

    def exists_by_numero(self, numero_ordem: str) -> bool:
        """Verifica se já existe uma ordem com o número especificado"""
        stmt = select(OrdemServicoModel.id).where(OrdemServicoModel.numero_ordem == numero_ordem)
        result = self.session.execute(stmt).scalar()
        return result is not None