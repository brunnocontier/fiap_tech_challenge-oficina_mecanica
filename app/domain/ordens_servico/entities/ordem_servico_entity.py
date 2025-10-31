from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from enum import Enum
from typing import List, Optional
from uuid import UUID, uuid4


class StatusOrdemServico(Enum):
    RECEBIDA = "RECEBIDA"
    EM_DIAGNOSTICO = "EM_DIAGNOSTICO"
    AGUARDANDO_APROVACAO = "AGUARDANDO_APROVACAO"
    EM_EXECUCAO = "EM_EXECUCAO"
    FINALIZADA = "FINALIZADA"
    ENTREGUE = "ENTREGUE"


@dataclass
class ItemOrdemServico:
    estoque_id: UUID
    codigo_produto: str
    nome_produto: str
    quantidade: int
    preco_unitario: Decimal
    preco_total: Decimal

    @classmethod
    def create(
        cls,
        estoque_id: UUID,
        codigo_produto: str,
        nome_produto: str,
        quantidade: int,
        preco_unitario: Decimal
    ) -> "ItemOrdemServico":
        preco_total = preco_unitario * quantidade
        return cls(
            estoque_id=estoque_id,
            codigo_produto=codigo_produto,
            nome_produto=nome_produto,
            quantidade=quantidade,
            preco_unitario=preco_unitario,
            preco_total=preco_total
        )


@dataclass
class ServicoOrdemServico:
    """Serviço incluído na ordem de serviço"""
    servico_id: str
    nome_servico: str
    descricao_servico: str
    preco_servico: Decimal
    prazo_servico: int


@dataclass
class OrdemServicoEntity:
    id: UUID
    numero_ordem: str
    cliente_id: str
    cliente_nome: str
    veiculo_id: Optional[str]
    status: StatusOrdemServico
    data_abertura: datetime
    data_conclusao: Optional[datetime]
    data_prevista: Optional[datetime]
    descricao_problema: str
    observacoes: Optional[str]
    servicos: List[ServicoOrdemServico]
    itens_estoque: List[ItemOrdemServico]
    valor_servicos: Decimal
    valor_pecas: Decimal
    valor_total: Decimal
    created_at: datetime
    updated_at: datetime

    @classmethod
    def create(
        cls,
        cliente_id: str,
        cliente_nome: str,
        descricao_problema: str,
        veiculo_id: Optional[str] = None,
        observacoes: Optional[str] = None
    ) -> "OrdemServicoEntity":
        now = datetime.now(timezone.utc)
        numero_ordem = cls._gerar_numero_ordem()
        
        return cls(
            id=uuid4(),
            numero_ordem=numero_ordem,
            cliente_id=cliente_id,
            cliente_nome=cliente_nome,
            veiculo_id=veiculo_id,
            status=StatusOrdemServico.RECEBIDA,
            data_abertura=now,
            data_conclusao=None,
            data_prevista=None,
            descricao_problema=descricao_problema,
            observacoes=observacoes,
            servicos=[],
            itens_estoque=[],
            valor_servicos=Decimal("0.00"),
            valor_pecas=Decimal("0.00"),
            valor_total=Decimal("0.00"),
            created_at=now,
            updated_at=now
        )

    @staticmethod
    def _gerar_numero_ordem() -> str:
        now = datetime.now(timezone.utc)
        return f"OS{now.strftime('%Y%m%d%H%M%S')}"

    def adicionar_servico(self, servico: ServicoOrdemServico) -> None:
        if self.status not in [StatusOrdemServico.RECEBIDA, StatusOrdemServico.EM_DIAGNOSTICO, StatusOrdemServico.AGUARDANDO_APROVACAO]:
            raise ValueError("Só é possível adicionar serviços em ordens recebidas, em diagnóstico ou aguardando aprovação")
        
        self.servicos.append(servico)
        self._recalcular_valores()
        self.updated_at = datetime.now(timezone.utc)

    def adicionar_item_estoque(self, item: ItemOrdemServico) -> None:
        if self.status in [StatusOrdemServico.FINALIZADA, StatusOrdemServico.ENTREGUE]:
            raise ValueError("Não é possível adicionar itens em ordens finalizadas ou entregues")
        
        self.itens_estoque.append(item)
        self._recalcular_valores()
        self.updated_at = datetime.now(timezone.utc)

    def remover_item_estoque(self, estoque_id: UUID) -> None:
        if self.status in [StatusOrdemServico.FINALIZADA, StatusOrdemServico.ENTREGUE]:
            raise ValueError("Não é possível remover itens de ordens finalizadas ou entregues")
        
        self.itens_estoque = [item for item in self.itens_estoque if item.estoque_id != estoque_id]
        self._recalcular_valores()
        self.updated_at = datetime.now(timezone.utc)

    def atualizar_status(self, novo_status: StatusOrdemServico) -> None:
        if self.status == StatusOrdemServico.ENTREGUE:
            raise ValueError("Não é possível alterar status de uma ordem já entregue")
        
        # Validações de transições de status
        transicoes_validas = {
            StatusOrdemServico.RECEBIDA: [StatusOrdemServico.EM_DIAGNOSTICO],
            StatusOrdemServico.EM_DIAGNOSTICO: [StatusOrdemServico.AGUARDANDO_APROVACAO, StatusOrdemServico.RECEBIDA],
            StatusOrdemServico.AGUARDANDO_APROVACAO: [StatusOrdemServico.EM_EXECUCAO, StatusOrdemServico.EM_DIAGNOSTICO],
            StatusOrdemServico.EM_EXECUCAO: [StatusOrdemServico.FINALIZADA, StatusOrdemServico.AGUARDANDO_APROVACAO],
            StatusOrdemServico.FINALIZADA: [StatusOrdemServico.ENTREGUE],
            StatusOrdemServico.ENTREGUE: []  # Status final, não pode ser alterado
        }
        
        if novo_status not in transicoes_validas.get(self.status, []):
            raise ValueError(f"Transição inválida: não é possível alterar de '{self.status.value}' para '{novo_status.value}'")
        
        self.status = novo_status
        
        if novo_status == StatusOrdemServico.FINALIZADA:
            self.data_conclusao = datetime.now(timezone.utc)
        
        self.updated_at = datetime.now(timezone.utc)

    def definir_data_prevista(self, data_prevista: datetime) -> None:
        if data_prevista < datetime.now(timezone.utc):
            raise ValueError("Data prevista não pode ser no passado")
        
        self.data_prevista = data_prevista
        self.updated_at = datetime.now(timezone.utc)

    def _recalcular_valores(self) -> None:
        self.valor_servicos = sum(servico.preco_servico for servico in self.servicos)
        self.valor_pecas = sum(item.preco_total for item in self.itens_estoque)
        self.valor_total = self.valor_servicos + self.valor_pecas

    def pode_ser_iniciada(self) -> bool:
        return self.status == StatusOrdemServico.AGUARDANDO_APROVACAO and len(self.servicos) > 0

    def pode_ser_finalizada(self) -> bool:
        return self.status == StatusOrdemServico.EM_EXECUCAO

    def pode_ser_entregue(self) -> bool:
        return self.status == StatusOrdemServico.FINALIZADA

    def esta_em_andamento(self) -> bool:
        return self.status in [
            StatusOrdemServico.EM_DIAGNOSTICO, 
            StatusOrdemServico.AGUARDANDO_APROVACAO, 
            StatusOrdemServico.EM_EXECUCAO
        ]

    def to_dict(self) -> dict:
        """Converte a entidade para dicionário"""
        return {
            "id": str(self.id),
            "numero_ordem": self.numero_ordem,
            "cliente_id": self.cliente_id,
            "cliente_nome": self.cliente_nome,
            "veiculo_id": self.veiculo_id,
            "status": self.status.value,
            "data_abertura": self.data_abertura.isoformat(),
            "data_conclusao": self.data_conclusao.isoformat() if self.data_conclusao else None,
            "data_prevista": self.data_prevista.isoformat() if self.data_prevista else None,
            "descricao_problema": self.descricao_problema,
            "observacoes": self.observacoes,
            "servicos": [
                {
                    "servico_id": servico.servico_id,
                    "nome_servico": servico.nome_servico,
                    "descricao_servico": servico.descricao_servico,
                    "preco_servico": str(servico.preco_servico),
                    "prazo_servico": servico.prazo_servico
                }
                for servico in self.servicos
            ],
            "itens_estoque": [
                {
                    "estoque_id": str(item.estoque_id),
                    "codigo_produto": item.codigo_produto,
                    "nome_produto": item.nome_produto,
                    "quantidade": item.quantidade,
                    "preco_unitario": str(item.preco_unitario),
                    "preco_total": str(item.preco_total)
                }
                for item in self.itens_estoque
            ],
            "valor_servicos": str(self.valor_servicos),
            "valor_pecas": str(self.valor_pecas),
            "valor_total": str(self.valor_total),
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }