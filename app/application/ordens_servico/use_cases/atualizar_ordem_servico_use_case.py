from uuid import UUID

from app.application.ordens_servico.dtos.ordem_servico_input import AtualizarOrdemServicoInput
from app.application.ordens_servico.dtos.ordem_servico_output import OrdemServicoOutput
from app.domain.ordens_servico.entities.ordem_servico_entity import StatusOrdemServico
from app.domain.ordens_servico.exceptions.ordem_servico_exceptions import (
    OrdemServicoNotFoundError,
    StatusInvalidoError
)
from app.domain.ordens_servico.repositories.ordem_servico_repository import OrdemServicoRepository as OrdemServicoRepositoryInterface


class AtualizarOrdemServicoUseCase:

    def __init__(self, ordem_repository: OrdemServicoRepositoryInterface):
        self.ordem_repository = ordem_repository

    def execute(self, ordem_id: str, input_data: AtualizarOrdemServicoInput) -> OrdemServicoOutput:
        """Atualiza uma ordem de serviço"""
        
        # 1. Buscar a ordem existente
        ordem = self.ordem_repository.read_by_id(UUID(ordem_id))
        if not ordem:
            raise OrdemServicoNotFoundError(f"Ordem de serviço com ID {ordem_id} não encontrada")

        # 2. Aplicar as atualizações
        if input_data.descricao_problema is not None:
            ordem.descricao_problema = input_data.descricao_problema

        if input_data.observacoes is not None:
            ordem.observacoes = input_data.observacoes

        if input_data.status is not None:
            novo_status = StatusOrdemServico(input_data.status)
            ordem.atualizar_status(novo_status)

        if input_data.data_prevista is not None:
            ordem.definir_data_prevista(input_data.data_prevista)

        # 3. Salvar as alterações
        ordem_atualizada = self.ordem_repository.update(ordem)

        # 4. Converter para DTO de saída
        return self._converter_para_output(ordem_atualizada)

    def _converter_para_output(self, ordem) -> OrdemServicoOutput:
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