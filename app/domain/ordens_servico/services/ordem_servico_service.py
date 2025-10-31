from decimal import Decimal
from typing import List
from uuid import UUID

from app.domain.estoque.entities.estoque_entity import EstoqueEntity
from app.domain.ordens_servico.entities.ordem_servico_entity import (
    ItemOrdemServico,
    OrdemServicoEntity,
    ServicoOrdemServico
)
from app.domain.servicos.entities.servicos_entity import ServicoEntity


class OrdemServicoService:

    def validar_itens_estoque(self, itens: List[ItemOrdemServico], estoque_disponivel: List[EstoqueEntity]) -> List[str]:
        """Valida se há estoque suficiente para todos os itens"""
        erros = []
        
        # Cria um dicionário de estoque por ID para consulta rápida
        estoque_dict = {item.id: item for item in estoque_disponivel}
        
        for item in itens:
            estoque = estoque_dict.get(item.estoque_id)
            
            if not estoque:
                erros.append(f"Item com ID {item.estoque_id} não encontrado no estoque")
                continue
            
            if not estoque.ativo:
                erros.append(f"Item {estoque.nome} está inativo")
                continue
            
            if estoque.quantidade_disponivel < item.quantidade:
                erros.append(
                    f"Estoque insuficiente para {estoque.nome}. "
                    f"Disponível: {estoque.quantidade_disponivel}, "
                    f"Solicitado: {item.quantidade}"
                )
        
        return erros

    def criar_item_ordem_servico(self, estoque: EstoqueEntity, quantidade: int) -> ItemOrdemServico:
        if quantidade <= 0:
            raise ValueError("Quantidade deve ser maior que zero")
        
        if estoque.quantidade_disponivel < quantidade:
            raise ValueError(f"Estoque insuficiente. Disponível: {estoque.quantidade_disponivel}")
        
        return ItemOrdemServico.create(
            estoque_id=estoque.id,
            codigo_produto=estoque.codigo.value,
            nome_produto=estoque.nome,
            quantidade=quantidade,
            preco_unitario=estoque.preco_unitario
        )

    def criar_servico_ordem_servico(self, servico: ServicoEntity) -> ServicoOrdemServico:
        return ServicoOrdemServico(
            servico_id=servico.id,
            nome_servico=servico.nome_servico,
            descricao_servico=servico.descricao_servico,
            preco_servico=servico.preco_servico,
            prazo_servico=servico.prazo_servico
        )

    def calcular_valor_total_ordem(self, servicos: List[ServicoOrdemServico], itens: List[ItemOrdemServico]) -> Decimal:
        valor_servicos = sum(servico.preco_servico for servico in servicos)
        valor_pecas = sum(item.preco_total for item in itens)
        return valor_servicos + valor_pecas

    def verificar_disponibilidade_estoque(self, estoque: EstoqueEntity, quantidade_solicitada: int) -> bool:
        return estoque.ativo and estoque.quantidade_disponivel >= quantidade_solicitada

    def reservar_estoque(self, estoque_items: List[EstoqueEntity], itens_ordem: List[ItemOrdemServico]) -> List[str]:
        erros = []
        
        # Em uma implementação real, isso deveria atualizar o estoque reservado
        # Por agora, apenas validamos se ainda há estoque suficiente
        estoque_dict = {item.id: item for item in estoque_items}
        
        for item in itens_ordem:
            estoque = estoque_dict.get(item.estoque_id)
            if estoque and estoque.quantidade_disponivel < item.quantidade:
                erros.append(f"Estoque insuficiente para {estoque.nome} durante a reserva")
        
        return erros