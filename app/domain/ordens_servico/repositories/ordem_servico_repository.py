from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID

from app.domain.ordens_servico.entities.ordem_servico_entity import OrdemServicoEntity, StatusOrdemServico


class OrdemServicoRepository(ABC):
    
    @abstractmethod
    def create(self, ordem: OrdemServicoEntity) -> OrdemServicoEntity:
        """Cria uma nova ordem de serviço"""
        pass

    @abstractmethod
    def read_by_id(self, ordem_id: UUID) -> Optional[OrdemServicoEntity]:
        """Busca ordem de serviço por ID"""
        pass

    @abstractmethod
    def read_by_numero(self, numero_ordem: str) -> Optional[OrdemServicoEntity]:
        """Busca ordem de serviço por número"""
        pass

    @abstractmethod
    def read_by_cliente_id(self, cliente_id: str) -> List[OrdemServicoEntity]:
        """Busca ordens de serviço por cliente"""
        pass

    @abstractmethod
    def read_by_status(self, status: StatusOrdemServico) -> List[OrdemServicoEntity]:
        """Busca ordens de serviço por status"""
        pass

    @abstractmethod
    def read_all(self, limit: int = 100, offset: int = 0) -> List[OrdemServicoEntity]:
        """Lista todas as ordens de serviço com paginação"""
        pass

    @abstractmethod
    def update(self, ordem: OrdemServicoEntity) -> OrdemServicoEntity:
        """Atualiza uma ordem de serviço"""
        pass

    @abstractmethod
    def delete(self, ordem_id: UUID) -> bool:
        """Remove uma ordem de serviço"""
        pass

    @abstractmethod
    def exists_by_numero(self, numero_ordem: str) -> bool:
        """Verifica se já existe uma ordem com o número especificado"""
        pass