from math import ceil
from typing import List, Optional
from uuid import UUID

from app.domain.estoque.entities.estoque_entity import EstoqueEntity
from app.domain.estoque.repositories.estoque_repository import EstoqueRepositoryInterface
from app.application.estoque.dtos.estoque_dto import (
    EstoqueCreate,
    EstoqueResponse,
    EstoqueOutput,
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

    async def criar_item_estoque(self, data: EstoqueCreate) -> EstoqueOutput:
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
        return EstoqueOutput.from_entity(created_estoque)

    async def obter_item_por_id(self, item_id: UUID) -> Optional[EstoqueOutput]:
        """Obtém um item do estoque por ID"""
        estoque = await self._repository.get_by_id(item_id)
        return EstoqueOutput.from_entity(estoque) if estoque else None

    async def obter_item_por_codigo(self, codigo: str) -> Optional[EstoqueOutput]:
        """Obtém um item do estoque por código"""
        estoque = await self._repository.get_by_codigo(codigo)
        return EstoqueOutput.from_entity(estoque) if estoque else None

    async def listar_itens(
        self,
        categoria: Optional[str] = None,
        ativo: bool = True,
    ) -> List[EstoqueOutput]:
        """Lista todos os itens do estoque com filtros"""
        estoques = await self._repository.get_all(
            skip=0, limit=1000, categoria=categoria, ativo=ativo
        )
        
        return [EstoqueOutput.from_entity(estoque) for estoque in estoques]

    async def atualizar_item(
        self, item_id: UUID, data: EstoqueUpdate
    ) -> Optional[EstoqueOutput]:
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
        return EstoqueOutput.from_entity(updated_estoque)

    async def atualizar_item_por_codigo(
        self, codigo: str, data: EstoqueUpdate
    ) -> Optional[EstoqueOutput]:
        """Atualiza um item do estoque pelo código"""
        estoque = await self._repository.get_by_codigo(codigo)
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
        return EstoqueOutput.from_entity(updated_estoque)

    async def movimentar_estoque(
        self, item_id: UUID, movimentacao: MovimentacaoEstoque
    ) -> Optional[EstoqueOutput]:
        """Realiza movimentação de entrada ou saída no estoque"""
        estoque = await self._repository.get_by_id(item_id)
        if not estoque:
            return None

        if movimentacao.tipo == "entrada":
            estoque.adicionar_estoque(movimentacao.quantidade)
        elif movimentacao.tipo == "saida":
            estoque.remover_estoque(movimentacao.quantidade)

        updated_estoque = await self._repository.update(estoque)
        return EstoqueOutput.from_entity(updated_estoque)

    async def deletar_item(self, item_id: UUID) -> bool:
        """Remove um item do estoque (soft delete)"""
        estoque = await self._repository.get_by_id(item_id)
        if not estoque:
            return False

        estoque.ativo = False
        await self._repository.update(estoque)
        return True

    async def deletar_item_por_codigo(self, codigo: str) -> bool:
        """Remove um item do estoque pelo código (soft delete)"""
        estoque = await self._repository.get_by_codigo(codigo)
        if not estoque:
            return False

        estoque.ativo = False
        await self._repository.update(estoque)
        return True

    async def obter_alertas_estoque_baixo(self) -> List[EstoqueBaixoAlert]:
        """Obtém itens com estoque abaixo do mínimo"""
        estoques = await self._repository.get_estoque_baixo()
        return [EstoqueBaixoAlert.from_entity(estoque) for estoque in estoques]

    async def buscar_itens_por_nome(self, nome: str) -> List[EstoqueOutput]:
        """Busca itens por nome"""
        estoques = await self._repository.search_by_name(nome)
        return [EstoqueOutput.from_entity(estoque) for estoque in estoques]