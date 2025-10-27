from typing import Optional

from app.domain.estoque.entities.estoque_entity import EstoqueEntity
from app.domain.estoque.value_objects.codigo_produto import CodigoProduto
from app.infrastructure.estoque.db.models.estoque_model import EstoqueModel


def to_entity(model: Optional[EstoqueModel]) -> Optional[EstoqueEntity]:
    """Converte ORM Model para Entity de domínio."""
    if not model:
        return None

    return EstoqueEntity(
        id=model.id,
        codigo=CodigoProduto(model.codigo),
        nome=model.nome,
        descricao=model.descricao,
        categoria=model.categoria,
        preco_unitario=model.preco_unitario,
        quantidade_disponivel=model.quantidade_disponivel,
        quantidade_minima=model.quantidade_minima,
        unidade_medida=model.unidade_medida,
        created_at=model.created_at,
        updated_at=model.updated_at,
        fornecedor=model.fornecedor,
        data_ultima_movimentacao=model.data_ultima_movimentacao,
        ativo=model.ativo,
    )


def to_model(entity: EstoqueEntity) -> EstoqueModel:
    """Converte Entity para Model."""
    return EstoqueModel(
        id=str(entity.id),
        codigo=str(entity.codigo),
        nome=entity.nome,
        descricao=entity.descricao,
        categoria=entity.categoria,
        preco_unitario=entity.preco_unitario,
        quantidade_disponivel=entity.quantidade_disponivel,
        quantidade_minima=entity.quantidade_minima,
        unidade_medida=entity.unidade_medida,
        fornecedor=entity.fornecedor,
        data_ultima_movimentacao=entity.data_ultima_movimentacao,
        ativo=entity.ativo,
        created_at=entity.created_at,
        updated_at=entity.updated_at,
    )


def update_model_from_entity(model: EstoqueModel, entity: EstoqueEntity) -> None:
    """Atualiza Model com dados da Entity."""
    model.codigo = str(entity.codigo)
    model.nome = entity.nome
    model.descricao = entity.descricao
    model.categoria = entity.categoria
    model.preco_unitario = entity.preco_unitario
    model.quantidade_disponivel = entity.quantidade_disponivel
    model.quantidade_minima = entity.quantidade_minima
    model.unidade_medida = entity.unidade_medida
    model.fornecedor = entity.fornecedor
    model.data_ultima_movimentacao = entity.data_ultima_movimentacao
    model.ativo = entity.ativo
    model.updated_at = entity.updated_at