from typing import List, Optional
from uuid import UUID
from sqlalchemy import and_, func, or_
from sqlalchemy.ext.asyncio import AsyncSession

from ....domain.estoque.entities.estoque_entity import EstoqueEntity
from ....domain.estoque.repositories.estoque_repository import EstoqueRepositoryInterface
from ..db.models.estoque_model import EstoqueModel
from ..mappers.estoque_entity_model import to_entity, to_model, update_model_from_entity


class EstoqueRepositoryImpl(EstoqueRepositoryInterface):
    def __init__(self, session: AsyncSession):
        self._session = session

    async def create(self, estoque: EstoqueEntity) -> EstoqueEntity:
        model = to_model(estoque)
        self._session.add(model)
        await self._session.commit()
        await self._session.refresh(model)
        return to_entity(model)

    async def get_by_id(self, estoque_id: UUID) -> Optional[EstoqueEntity]:
        result = await self._session.get(EstoqueModel, str(estoque_id))
        return to_entity(result)

    async def get_by_codigo(self, codigo: str) -> Optional[EstoqueEntity]:
        from sqlalchemy import select
        
        stmt = select(EstoqueModel).where(EstoqueModel.codigo == codigo)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        return to_entity(model)

    async def get_all(
        self, 
        skip: int = 0, 
        limit: int = 100,
        categoria: Optional[str] = None,
        ativo: bool = True
    ) -> List[EstoqueEntity]:
        from sqlalchemy import select
        
        stmt = select(EstoqueModel).where(EstoqueModel.ativo == ativo)
        
        if categoria:
            stmt = stmt.where(EstoqueModel.categoria == categoria)
        
        stmt = stmt.offset(skip).limit(limit).order_by(EstoqueModel.nome)
        
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [to_entity(model) for model in models]

    async def update(self, estoque: EstoqueEntity) -> EstoqueEntity:
        model = await self._session.get(EstoqueModel, str(estoque.id))
        if not model:
            raise ValueError(f"Estoque com ID {estoque.id} não encontrado")
        
        update_model_from_entity(model, estoque)
        await self._session.commit()
        await self._session.refresh(model)
        return to_entity(model)

    async def delete(self, estoque_id: UUID) -> bool:
        model = await self._session.get(EstoqueModel, str(estoque_id))
        if not model:
            return False
        
        await self._session.delete(model)
        await self._session.commit()
        return True

    async def get_estoque_baixo(self) -> List[EstoqueEntity]:
        from sqlalchemy import select
        
        stmt = select(EstoqueModel).where(
            and_(
                EstoqueModel.ativo == True,
                EstoqueModel.quantidade_disponivel <= EstoqueModel.quantidade_minima
            )
        ).order_by(EstoqueModel.nome)
        
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [to_entity(model) for model in models]

    async def search_by_name(self, nome: str) -> List[EstoqueEntity]:
        from sqlalchemy import select
        
        stmt = select(EstoqueModel).where(
            and_(
                EstoqueModel.ativo == True,
                or_(
                    EstoqueModel.nome.ilike(f"%{nome}%"),
                    EstoqueModel.descricao.ilike(f"%{nome}%")
                )
            )
        ).order_by(EstoqueModel.nome)
        
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [to_entity(model) for model in models]

    async def count_total(self, categoria: Optional[str] = None, ativo: bool = True) -> int:
        from sqlalchemy import select
        
        stmt = select(func.count(EstoqueModel.id)).where(EstoqueModel.ativo == ativo)
        
        if categoria:
            stmt = stmt.where(EstoqueModel.categoria == categoria)
        
        result = await self._session.execute(stmt)
        return result.scalar() or 0