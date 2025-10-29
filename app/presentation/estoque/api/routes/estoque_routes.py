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
from app.presentation.estoque.api.dependencies.estoque_dependencies import get_estoque_use_case, get_current_user

router = APIRouter()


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
    token: str = Depends(get_current_user),
):
    try:
        return await use_case.criar_item_estoque(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/codigo/{codigo}",
    response_model=EstoqueOutput,
    summary="Obter item por código",
    description="Obtém um item do estoque pelo código único",
)
async def obter_item_por_codigo(
    codigo: str,
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
    token: str = Depends(get_current_user),
):
    item = await use_case.obter_item_por_codigo(codigo)
    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return item


@router.get(
    "/",
    response_model=List[EstoqueOutput],
    summary="Listar itens do estoque",
    description="Lista todos os itens do estoque com filtros",
)
async def listar_itens(
    categoria: Optional[str] = Query(None, description="Filtrar por categoria"),
    ativo: bool = Query(True, description="Filtrar por status ativo"),
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
    token: str = Depends(get_current_user),
):
    return await use_case.listar_itens(categoria=categoria, ativo=ativo)


@router.put(
    "/codigo/{codigo}",
    response_model=EstoqueOutput,
    summary="Atualizar item do estoque",
    description="Atualiza informações de um item do estoque pelo código",
)
async def atualizar_item(
    codigo: str,
    data: EstoqueUpdateInput,
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
    token: str = Depends(get_current_user),
):
    try:
        item = await use_case.atualizar_item_por_codigo(codigo, data)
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
    token: str = Depends(get_current_user),
):
    try:
        item = await use_case.movimentar_estoque(item_id, movimentacao)
        if not item:
            raise HTTPException(status_code=404, detail="Item não encontrado")
        return item
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete(
    "/codigo/{codigo}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Desativar item do estoque",
    description="Desativa um item do estoque pelo código (soft delete)",
)
async def deletar_item(
    codigo: str,
    use_case: EstoqueUseCase = Depends(get_estoque_use_case),
    token: str = Depends(get_current_user),
):
    success = await use_case.deletar_item_por_codigo(codigo)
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
    token: str = Depends(get_current_user),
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
    token: str = Depends(get_current_user),
):
    return await use_case.buscar_itens_por_nome(nome)