from typing import List
from uuid import UUID

from app.application.ordens_servico.dtos.ordem_servico_input import CriarOrdemServicoInput
from app.application.ordens_servico.dtos.ordem_servico_output import (
    OrdemServicoOutput,
    ItemOrdemServicoOutput,
    ServicoOrdemServicoOutput
)
from app.domain.estoque.repositories.estoque_repository import EstoqueRepositoryInterface
from app.domain.ordens_servico.entities.ordem_servico_entity import OrdemServicoEntity
from app.domain.ordens_servico.exceptions.ordem_servico_exceptions import (
    ClienteNotFoundError,
    EstoqueInsuficienteError,
    ServicoNotFoundError,
    OrdemServicoValidationError
)
from app.domain.ordens_servico.repositories.ordem_servico_repository import OrdemServicoRepository as OrdemServicoRepositoryInterface
from app.domain.ordens_servico.services.ordem_servico_service import OrdemServicoService
from app.domain.servicos.repositories.servicos_repository import ServicoRepository
from app.domain.users.repositories.user_repository import UserRepository


class CriarOrdemServicoUseCase:

    def __init__(
        self,
        ordem_repository: OrdemServicoRepositoryInterface,
        user_repository: UserRepository,
        servico_repository: ServicoRepository,
        estoque_repository: EstoqueRepositoryInterface,
        ordem_service: OrdemServicoService
    ):
        self.ordem_repository = ordem_repository
        self.user_repository = user_repository
        self.servico_repository = servico_repository
        self.estoque_repository = estoque_repository
        self.ordem_service = ordem_service

    async def execute(self, input_data: CriarOrdemServicoInput) -> OrdemServicoOutput:
        """Executa a criação da ordem de serviço"""
        
        # 1. Validar se o cliente existe
        cliente = self.user_repository.read_by_id(input_data.cliente_id)
        if not cliente:
            raise ClienteNotFoundError(f"Cliente com ID {input_data.cliente_id} não encontrado")

        # 2. Criar a ordem de serviço básica
        ordem = OrdemServicoEntity.create(
            cliente_id=input_data.cliente_id,
            cliente_nome=cliente.name,
            descricao_problema=input_data.descricao_problema,
            veiculo_id=input_data.veiculo_id,
            observacoes=input_data.observacoes
        )

        # 3. Adicionar serviços se fornecidos
        if input_data.servicos:
            self._adicionar_servicos(ordem, input_data.servicos)

        # 4. Adicionar itens de estoque se fornecidos
        if input_data.itens_estoque:
            await self._adicionar_itens_estoque(ordem, input_data.itens_estoque)

        # 5. Validar a ordem completa
        self._validar_ordem(ordem)

        # 6. Salvar a ordem no repositório
        ordem_salva = self.ordem_repository.create(ordem)

        # 7. Atualizar o estoque (reduzir quantidades)
        await self._atualizar_estoque(input_data.itens_estoque)

        # 8. Converter para DTO de saída
        return self._converter_para_output(ordem_salva)

    def _adicionar_servicos(self, ordem: OrdemServicoEntity, servicos_input: List) -> None:
        for servico_input in servicos_input:
            servico = self.servico_repository.read_by_id(servico_input.servico_id)
            if not servico:
                raise ServicoNotFoundError(f"Serviço com ID {servico_input.servico_id} não encontrado")
            
            servico_ordem = self.ordem_service.criar_servico_ordem_servico(servico)
            ordem.adicionar_servico(servico_ordem)

    async def _adicionar_itens_estoque(self, ordem: OrdemServicoEntity, itens_input: List) -> None:
        for item_input in itens_input:
            estoque = await self.estoque_repository.get_by_id(UUID(item_input.estoque_id))
            if not estoque:
                raise EstoqueInsuficienteError(f"Item de estoque com ID {item_input.estoque_id} não encontrado")
            
            # Verificar disponibilidade
            if not self.ordem_service.verificar_disponibilidade_estoque(estoque, item_input.quantidade):
                raise EstoqueInsuficienteError(
                    f"Estoque insuficiente para {estoque.nome}. "
                    f"Disponível: {estoque.quantidade_disponivel}, Solicitado: {item_input.quantidade}"
                )
            
            item_ordem = self.ordem_service.criar_item_ordem_servico(estoque, item_input.quantidade)
            ordem.adicionar_item_estoque(item_ordem)

    def _validar_ordem(self, ordem: OrdemServicoEntity) -> None:
        if not ordem.servicos and not ordem.itens_estoque:
            raise OrdemServicoValidationError("A ordem deve conter pelo menos um serviço ou item de estoque")

    async def _atualizar_estoque(self, itens_input: List) -> None:
        for item_input in itens_input:
            estoque = await self.estoque_repository.get_by_id(UUID(item_input.estoque_id))
            if estoque:
                estoque.remover_estoque(item_input.quantidade)
                await self.estoque_repository.update(estoque)

    def _converter_para_output(self, ordem: OrdemServicoEntity) -> OrdemServicoOutput:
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