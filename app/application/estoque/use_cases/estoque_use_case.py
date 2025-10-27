from math import ceil
from typing import List, Optional
from uuid import UUID

from app.domain.estoque.entities.estoque_entity import EstoqueEntity
from app.domain.estoque.repositories.estoque_repository import EstoqueRepositoryInterface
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
)


class EstoqueUseCase:
    def __init__(self, estoque_repository: EstoqueRepositoryInterface):
        self._repository = estoque_repository

    async def criar_item_estoque(self, data: EstoqueCreate) -> EstoqueResponse:
        """Cria um novo item no estoque"""
        # Verifica se já existe item com o mesmo código
        existing = await self._repository.get_by_codigo(data.codigo)
        if existing:
            raise ValueError(f"Já existe um item com o código: {data.codigo}")

        estoque = EstoqueEntity.create(
            codigo=data.codigo,
            nome=data.nome,
            descricao=data.descricao,
            categoria=data.categoria,
            preco_unitario=data.preco_unitario,
            quantidade_disponivel=data.quantidade_disponivel,
            quantidade_minima=data.quantidade_minima,
            unidade_medida=data.unidade_medida,
            fornecedor=data.fornecedor,
        )

        created_estoque = await self._repository.create(estoque)
        return EstoqueResponse.from_entity(created_estoque)

    async def obter_item_por_id(self, item_id: UUID) -> Optional[EstoqueResponse]:
        """Obtém um item do estoque por ID"""
        estoque = await self._repository.get_by_id(item_id)
        return EstoqueResponse.from_entity(estoque) if estoque else None

    async def obter_item_por_codigo(self, codigo: str) -> Optional[EstoqueResponse]:
        """Obtém um item do estoque por código"""
        estoque = await self._repository.get_by_codigo(codigo)
        return EstoqueResponse.from_entity(estoque) if estoque else None

    async def listar_itens(
        self,
        page: int = 1,
        size: int = 100,
        categoria: Optional[str] = None,
        ativo: bool = True,
    ) -> EstoqueList:
        """Lista itens do estoque com paginação e filtros"""
        skip = (page - 1) * size
        
        estoques = await self._repository.get_all(
            skip=skip, limit=size, categoria=categoria, ativo=ativo
        )
        total = await self._repository.count_total(categoria=categoria, ativo=ativo)
        
        items = [EstoqueResponse.from_entity(estoque) for estoque in estoques]
        pages = ceil(total / size) if total > 0 else 1
        
        return EstoqueList(
            items=items,
            total=total,
            page=page,
            size=size,
            pages=pages
        )

    async def atualizar_item(
        self, item_id: UUID, data: EstoqueUpdate
    ) -> Optional[EstoqueResponse]:
        """Atualiza um item do estoque"""
        estoque = await self._repository.get_by_id(item_id)
        if not estoque:
            return None

        # Atualiza usando o método da entidade
        estoque.atualizar_informacoes(
            nome=data.nome,
            descricao=data.descricao,
            categoria=data.categoria,
            quantidade_minima=data.quantidade_minima,
            unidade_medida=data.unidade_medida,
            fornecedor=data.fornecedor,
        )
        
        if data.preco_unitario is not None:
            estoque.atualizar_preco(data.preco_unitario)
        
        if data.ativo is not None:
            estoque.ativo = data.ativo

        updated_estoque = await self._repository.update(estoque)
        return EstoqueResponse.from_entity(updated_estoque)

    async def movimentar_estoque(
        self, item_id: UUID, movimentacao: MovimentacaoEstoque
    ) -> Optional[EstoqueResponse]:
        """Realiza movimentação de entrada ou saída no estoque"""
        estoque = await self._repository.get_by_id(item_id)
        if not estoque:
            return None

        if movimentacao.tipo == "entrada":
            estoque.adicionar_estoque(movimentacao.quantidade)
        elif movimentacao.tipo == "saida":
            estoque.remover_estoque(movimentacao.quantidade)

        updated_estoque = await self._repository.update(estoque)
        return EstoqueResponse.from_entity(updated_estoque)

    async def deletar_item(self, item_id: UUID) -> bool:
        """Remove um item do estoque (soft delete)"""
        estoque = await self._repository.get_by_id(item_id)
        if not estoque:
            return False

        estoque.ativo = False
        await self._repository.update(estoque)
        return True

    async def obter_alertas_estoque_baixo(self) -> List[EstoqueBaixoAlert]:
        """Obtém itens com estoque abaixo do mínimo"""
        estoques = await self._repository.get_estoque_baixo()
        return [EstoqueBaixoAlert.from_entity(estoque) for estoque in estoques]

    async def buscar_itens_por_nome(self, nome: str) -> List[EstoqueResponse]:
        """Busca itens por nome"""
        estoques = await self._repository.search_by_name(nome)
        return [EstoqueResponse.from_entity(estoque) for estoque in estoques]