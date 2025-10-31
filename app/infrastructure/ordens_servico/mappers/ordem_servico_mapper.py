from decimal import Decimal
from typing import List, Optional
from uuid import UUID

from app.domain.ordens_servico.entities.ordem_servico_entity import (
    OrdemServicoEntity,
    StatusOrdemServico,
    ServicoOrdemServico,
    ItemOrdemServico
)
from app.infrastructure.ordens_servico.db.models.ordem_servico_model import (
    OrdemServicoModel,
    ServicoOrdemServicoModel,
    ItemOrdemServicoModel
)


def to_model(ordem: OrdemServicoEntity) -> OrdemServicoModel:
    """Converte entidade OrdemServico para modelo de banco de dados"""
    return OrdemServicoModel(
        id=str(ordem.id),
        numero_ordem=ordem.numero_ordem,
        cliente_id=ordem.cliente_id,
        cliente_nome=ordem.cliente_nome,
        veiculo_id=ordem.veiculo_id,
        status=ordem.status.value,
        data_abertura=ordem.data_abertura,
        data_conclusao=ordem.data_conclusao,
        data_prevista=ordem.data_prevista,
        descricao_problema=ordem.descricao_problema,
        observacoes=ordem.observacoes,
        valor_servicos=ordem.valor_servicos,
        valor_pecas=ordem.valor_pecas,
        valor_total=ordem.valor_total,
        created_at=ordem.created_at,
        updated_at=ordem.updated_at,
        servicos=[to_servico_model(servico, str(ordem.id)) for servico in ordem.servicos],
        itens_estoque=[to_item_model(item, str(ordem.id)) for item in ordem.itens_estoque]
    )


def to_entity(model: OrdemServicoModel) -> Optional[OrdemServicoEntity]:
    """Converte modelo de banco de dados para entidade OrdemServico"""
    if not model:
        return None

    return OrdemServicoEntity(
        id=UUID(model.id),
        numero_ordem=model.numero_ordem,
        cliente_id=model.cliente_id,
        cliente_nome=model.cliente_nome,
        veiculo_id=model.veiculo_id,
        status=StatusOrdemServico(model.status),
        data_abertura=model.data_abertura,
        data_conclusao=model.data_conclusao,
        data_prevista=model.data_prevista,
        descricao_problema=model.descricao_problema,
        observacoes=model.observacoes,
        servicos=[to_servico_entity(servico) for servico in model.servicos],
        itens_estoque=[to_item_entity(item) for item in model.itens_estoque],
        valor_servicos=model.valor_servicos,
        valor_pecas=model.valor_pecas,
        valor_total=model.valor_total,
        created_at=model.created_at,
        updated_at=model.updated_at
    )


def to_servico_model(servico: ServicoOrdemServico, ordem_id: str) -> ServicoOrdemServicoModel:
    """Converte ServicoOrdemServico para modelo de banco"""
    return ServicoOrdemServicoModel(
        ordem_servico_id=ordem_id,
        servico_id=servico.servico_id,
        nome_servico=servico.nome_servico,
        descricao_servico=servico.descricao_servico,
        preco_servico=servico.preco_servico,
        prazo_servico=servico.prazo_servico
    )


def to_servico_entity(model: ServicoOrdemServicoModel) -> ServicoOrdemServico:
    """Converte modelo de banco para ServicoOrdemServico"""
    return ServicoOrdemServico(
        servico_id=model.servico_id,
        nome_servico=model.nome_servico,
        descricao_servico=model.descricao_servico,
        preco_servico=model.preco_servico,
        prazo_servico=model.prazo_servico
    )


def to_item_model(item: ItemOrdemServico, ordem_id: str) -> ItemOrdemServicoModel:
    """Converte ItemOrdemServico para modelo de banco"""
    return ItemOrdemServicoModel(
        ordem_servico_id=ordem_id,
        estoque_id=str(item.estoque_id),
        codigo_produto=item.codigo_produto,
        nome_produto=item.nome_produto,
        quantidade=item.quantidade,
        preco_unitario=item.preco_unitario,
        preco_total=item.preco_total
    )


def to_item_entity(model: ItemOrdemServicoModel) -> ItemOrdemServico:
    """Converte modelo de banco para ItemOrdemServico"""
    return ItemOrdemServico(
        estoque_id=UUID(model.estoque_id),
        codigo_produto=model.codigo_produto,
        nome_produto=model.nome_produto,
        quantidade=model.quantidade,
        preco_unitario=model.preco_unitario,
        preco_total=model.preco_total
    )