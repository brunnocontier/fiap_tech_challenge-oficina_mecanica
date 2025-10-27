from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID

from ..entities.estoque_entity import EstoqueEntity


class EstoqueRepositoryInterface(ABC):
    
    @abstractmethod
    async def create(self, estoque: EstoqueEntity) -> EstoqueEntity:
        pass
    
    @abstractmethod
    async def get_by_id(self, estoque_id: UUID) -> Optional[EstoqueEntity]:
        pass
    
    @abstractmethod
    async def get_by_codigo(self, codigo: str) -> Optional[EstoqueEntity]:
        pass
    
    @abstractmethod
    async def get_all(
        self, 
        skip: int = 0, 
        limit: int = 100,
        categoria: Optional[str] = None,
        ativo: bool = True
    ) -> List[EstoqueEntity]:
        pass
    
    @abstractmethod
    async def update(self, estoque: EstoqueEntity) -> EstoqueEntity:
        pass
    
    @abstractmethod
    async def delete(self, estoque_id: UUID) -> bool:
        pass
    
    @abstractmethod
    async def get_estoque_baixo(self) -> List[EstoqueEntity]:
        pass
    
    @abstractmethod
    async def search_by_name(self, nome: str) -> List[EstoqueEntity]:
        pass