from typing import AsyncGenerator, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.estoque.dtos.estoque_dto import (
    EstoqueCreate,
    EstoqueResponse,
    EstoqueUpdate,
    MovimentacaoEstoque,
    EstoqueList,
    EstoqueBaixoAlert,
    EstoqueCreateInput,
    EstoqueUpdateInput,
    EstoqueMovimentacaoInput,
    EstoqueOutput,
    EstoqueListaOutput,
    EstoqueResumoOutput,
)
from app.application.estoque.use_cases.estoque_use_case import EstoqueUseCase
from app.infrastructure.estoque.repositories.estoque_repository import EstoqueRepositoryImpl

router = APIRouter()


async def get_estoque_use_case() -> EstoqueUseCase:
    # TODO: Implement proper async dependency injection
    # For now, creating a basic mock implementation to avoid NoneType errors
    from app.domain.estoque.repositories.estoque_repository import EstoqueRepositoryInterface
    from typing import List, Optional
    from uuid import UUID
    from app.domain.estoque.entities.estoque_entity import EstoqueEntity
    
    class MockEstoqueRepository(EstoqueRepositoryInterface):
        async def create(self, estoque: EstoqueEntity) -> EstoqueEntity:
            raise HTTPException(status_code=501, detail="Repository not implemented")
        async def get_by_id(self, estoque_id: UUID) -> Optional[EstoqueEntity]:
            raise HTTPException(status_code=501, detail="Repository not implemented")
        async def get_by_codigo(self, codigo: str) -> Optional[EstoqueEntity]:
            raise HTTPException(status_code=501, detail="Repository not implemented")
        async def get_all(self, skip: int = 0, limit: int = 100, categoria: Optional[str] = None, ativo: bool = True) -> List[EstoqueEntity]:
            raise HTTPException(status_code=501, detail="Repository not implemented")
        async def update(self, estoque: EstoqueEntity) -> EstoqueEntity:
            raise HTTPException(status_code=501, detail="Repository not implemented")
        async def delete(self, estoque_id: UUID) -> bool:
            raise HTTPException(status_code=501, detail="Repository not implemented")
        async def get_estoque_baixo(self) -> List[EstoqueEntity]:
            raise HTTPException(status_code=501, detail="Repository not implemented")
        async def search_by_name(self, nome: str) -> List[EstoqueEntity]:
            raise HTTPException(status_code=501, detail="Repository not implemented")
        async def count_total(self, categoria: Optional[str] = None, ativo: bool = True) -> int:
            raise HTTPException(status_code=501, detail="Repository not implemented")
    
    mock_repository = MockEstoqueRepository()
    return EstoqueUseCase(mock_repository)


@router.post(
    "/",
    response_model=EstoqueOutput,
    status_code=status.HTTP_201_CREATED,
    summary="Criar item no estoque",
    description="Cria um novo item no estoque com código único",
)
async def criar_item(
    data: EstoqueCreateInput,
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
):
    try:
        return await use_case.criar_item_estoque(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/{item_id}",
    response_model=EstoqueOutput,
    summary="Obter item por ID",
    description="Obtém detalhes de um item específico do estoque",
)
async def obter_item_por_id(
    item_id: UUID,
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
):
    item = await use_case.obter_item_por_id(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return item


@router.get(
    "/codigo/{codigo}",
    response_model=EstoqueOutput,
    summary="Obter item por código",
    description="Obtém um item do estoque pelo código único",
)
async def obter_item_por_codigo(
    codigo: str,
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
):
    item = await use_case.obter_item_por_codigo(codigo)
    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return item


@router.get(
    "/",
    response_model=EstoqueListaOutput,
    summary="Listar itens do estoque",
    description="Lista itens do estoque com paginação e filtros",
)
async def listar_itens(
    page: int = Query(1, ge=1, description="Número da página"),
    size: int = Query(50, ge=1, le=100, description="Itens por página"),
    categoria: Optional[str] = Query(None, description="Filtrar por categoria"),
    ativo: bool = Query(True, description="Filtrar por status ativo"),
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
):
    return await use_case.listar_itens(
        page=page, size=size, categoria=categoria, ativo=ativo
    )


@router.put(
    "/{item_id}",
    response_model=EstoqueOutput,
    summary="Atualizar item do estoque",
    description="Atualiza informações de um item do estoque",
)
async def atualizar_item(
    item_id: UUID,
    data: EstoqueUpdateInput,
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
):
    try:
        item = await use_case.atualizar_item(item_id, data)
        if not item:
            raise HTTPException(status_code=404, detail="Item não encontrado")
        return item
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/{item_id}/movimentacao",
    response_model=EstoqueOutput,
    summary="Movimentar estoque",
    description="Realiza entrada ou saída de itens no estoque",
)
async def movimentar_estoque(
    item_id: UUID,
    movimentacao: EstoqueMovimentacaoInput,
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
):
    try:
        item = await use_case.movimentar_estoque(item_id, movimentacao)
        if not item:
            raise HTTPException(status_code=404, detail="Item não encontrado")
        return item
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete(
    "/{item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Desativar item do estoque",
    description="Desativa um item do estoque (soft delete)",
)
async def deletar_item(
    item_id: UUID,
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
):
    success = await use_case.deletar_item(item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Item não encontrado")


@router.get(
    "/alertas/estoque_baixo",
    response_model=List[EstoqueResumoOutput],
    summary="Alertas de estoque baixo",
    description="Obtém itens com estoque abaixo do mínimo configurado",
)
async def alertas_estoque_baixo(
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
):
    return await use_case.obter_alertas_estoque_baixo()


@router.get(
    "/buscar/{nome}",
    response_model=List[EstoqueOutput],
    summary="Buscar itens por nome",
    description="Busca itens do estoque por nome ou descrição",
)
async def buscar_por_nome(
    nome: str,
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
):
    return await use_case.buscar_itens_por_nome(nome)