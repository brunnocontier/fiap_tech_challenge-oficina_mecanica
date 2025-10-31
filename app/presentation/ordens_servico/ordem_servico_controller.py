from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.application.ordens_servico.dtos.ordem_servico_input import CriarOrdemServicoInput, AtualizarOrdemServicoInput
from app.application.ordens_servico.dtos.ordem_servico_output import OrdemServicoOutput, OrdemServicoResumoOutput
from app.application.ordens_servico.use_cases.criar_ordem_servico_use_case import CriarOrdemServicoUseCase
from app.application.ordens_servico.use_cases.listar_ordens_servico_use_case import (
    ListarOrdensServicoUseCase,
    BuscarOrdemServicoUseCase
)
from app.application.ordens_servico.use_cases.atualizar_ordem_servico_use_case import AtualizarOrdemServicoUseCase
from app.domain.ordens_servico.exceptions.ordem_servico_exceptions import (
    OrdemServicoNotFoundError,
    EstoqueInsuficienteError,
    ClienteNotFoundError,
    ServicoNotFoundError,
    OrdemServicoValidationError
)
from app.domain.ordens_servico.services.ordem_servico_service import OrdemServicoService
from app.presentation.ordens_servico.api.dependencies.ordem_servico_dependencies import (
    get_criar_ordem_use_case,
    get_listar_ordens_use_case,
    get_buscar_ordem_use_case,
    get_atualizar_ordem_use_case,
    get_ordem_servico_repository
)

router = APIRouter(prefix="/ordens-servico", tags=["Ordens de Serviço"])


@router.post("/", response_model=OrdemServicoOutput, status_code=status.HTTP_201_CREATED)
async def criar_ordem_servico(
    ordem_data: CriarOrdemServicoInput,
    use_case: CriarOrdemServicoUseCase = Depends(get_criar_ordem_use_case)
) -> OrdemServicoOutput:
    """Cria uma nova ordem de serviço"""
    try:
        return await use_case.execute(ordem_data)
    except ClienteNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except ServicoNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except EstoqueInsuficienteError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except OrdemServicoValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/", response_model=List[OrdemServicoResumoOutput])
def listar_ordens_servico(
    limit: int = 100,
    offset: int = 0,
    use_case: ListarOrdensServicoUseCase = Depends(get_listar_ordens_use_case)
) -> List[OrdemServicoResumoOutput]:
    """Lista ordens de serviço com paginação"""
    return use_case.execute(limit=limit, offset=offset)


@router.get("/{ordem_id}", response_model=OrdemServicoOutput)
def buscar_ordem_servico(
    ordem_id: str,
    use_case: BuscarOrdemServicoUseCase = Depends(get_buscar_ordem_use_case)
) -> OrdemServicoOutput:
    """Busca uma ordem de serviço específica"""
    try:
        return use_case.execute(ordem_id)
    except OrdemServicoNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{ordem_id}", response_model=OrdemServicoOutput)
def atualizar_ordem_servico(
    ordem_id: str,
    ordem_data: AtualizarOrdemServicoInput,
    use_case: AtualizarOrdemServicoUseCase = Depends(get_atualizar_ordem_use_case)
) -> OrdemServicoOutput:
    """Atualiza uma ordem de serviço"""
    try:
        return use_case.execute(ordem_id, ordem_data)
    except OrdemServicoNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


# Endpoint adicional para buscar ordens por cliente
@router.get("/cliente/{cliente_id}", response_model=List[OrdemServicoResumoOutput])
def listar_ordens_por_cliente(
    cliente_id: str,
    ordem_repo=Depends(get_ordem_servico_repository)
) -> List[OrdemServicoResumoOutput]:
    """Lista ordens de serviço de um cliente específico"""
    ordens = ordem_repo.read_by_cliente_id(cliente_id)
    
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