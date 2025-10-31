from typing import List
from uuid import UUID

from app.application.ordens_servico.dtos.ordem_servico_output import OrdemServicoOutput, OrdemServicoResumoOutput
from app.domain.ordens_servico.exceptions.ordem_servico_exceptions import OrdemServicoNotFoundError
from app.domain.ordens_servico.repositories.ordem_servico_repository import OrdemServicoRepository as OrdemServicoRepositoryInterface


class ListarOrdensServicoUseCase:

    def __init__(self, ordem_repository: OrdemServicoRepositoryInterface):
        self.ordem_repository = ordem_repository

    def execute(self, limit: int = 100, offset: int = 0) -> List[OrdemServicoResumoOutput]:
        """Lista ordens de serviço com paginação"""
        ordens = self.ordem_repository.read_all(limit=limit, offset=offset)
        
        return [
            OrdemServicoResumoOutput(
                id=str(ordem.id),
                numero_ordem=ordem.numero_ordem,
                cliente_nome=ordem.cliente_nome,
                status=ordem.status.value,
                data_abertura=ordem.data_abertura,
                data_prevista=ordem.data_prevista,
                valor_total=str(ordem.valor_total)
            )
            for ordem in ordens
        ]


class BuscarOrdemServicoUseCase:
    def __init__(self, ordem_repository: OrdemServicoRepositoryInterface):
        self.ordem_repository = ordem_repository

    def execute(self, ordem_id: str) -> OrdemServicoOutput:
        """Busca uma ordem de serviço por ID"""
        ordem = self.ordem_repository.read_by_id(UUID(ordem_id))
        
        if not ordem:
            raise OrdemServicoNotFoundError(f"Ordem de serviço com ID {ordem_id} não encontrada")

        return self._converter_para_output(ordem)

    def _converter_para_output(self, ordem) -> OrdemServicoOutput:
        """Converte entidade para DTO de saída"""
        from app.application.ordens_servico.dtos.ordem_servico_output import (
            ItemOrdemServicoOutput,
            ServicoOrdemServicoOutput
        )
        
        return OrdemServicoOutput(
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
            servicos=[
                ServicoOrdemServicoOutput(
                    servico_id=servico.servico_id,
                    nome_servico=servico.nome_servico,
                    descricao_servico=servico.descricao_servico,
                    preco_servico=str(servico.preco_servico),
                    prazo_servico=servico.prazo_servico
                )
                for servico in ordem.servicos
            ],
            itens_estoque=[
                ItemOrdemServicoOutput(
                    estoque_id=str(item.estoque_id),
                    codigo_produto=item.codigo_produto,
                    nome_produto=item.nome_produto,
                    quantidade=item.quantidade,
                    preco_unitario=str(item.preco_unitario),
                    preco_total=str(item.preco_total)
                )
                for item in ordem.itens_estoque
            ],
            valor_servicos=str(ordem.valor_servicos),
            valor_pecas=str(ordem.valor_pecas),
            valor_total=str(ordem.valor_total),
            created_at=ordem.created_at,
            updated_at=ordem.updated_at
        )