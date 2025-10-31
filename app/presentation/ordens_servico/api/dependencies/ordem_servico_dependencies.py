from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.ordens_servico.use_cases.criar_ordem_servico_use_case import CriarOrdemServicoUseCase
from app.application.ordens_servico.use_cases.listar_ordens_servico_use_case import (
    ListarOrdensServicoUseCase,
    BuscarOrdemServicoUseCase
)
from app.application.ordens_servico.use_cases.atualizar_ordem_servico_use_case import AtualizarOrdemServicoUseCase
from app.core.db import string_connection
from app.domain.ordens_servico.services.ordem_servico_service import OrdemServicoService
from app.infrastructure.database.connection import ConnectionSqlAlchemy
from app.infrastructure.ordens_servico.repositories.ordem_servico_repository_impl import OrdemServicoRepository
from app.infrastructure.users.repositories.user_repository_impl import SqlAlchemyUserRepository

db_connection = ConnectionSqlAlchemy(string_connection=string_connection)


def get_db_connection() -> Session:
    with db_connection.get_session() as session:
        return session


def get_ordem_servico_repository(session=Depends(get_db_connection)):
    return OrdemServicoRepository(session=session)


def get_user_repository(session=Depends(get_db_connection)):
    return SqlAlchemyUserRepository(session=session)


def get_ordem_servico_service():
    return OrdemServicoService()


def get_criar_ordem_use_case(
    ordem_repo=Depends(get_ordem_servico_repository),
    user_repo=Depends(get_user_repository),
    ordem_service=Depends(get_ordem_servico_service)
) -> CriarOrdemServicoUseCase:
    # Por enquanto, passando None para os repositórios não implementados
    return CriarOrdemServicoUseCase(
        ordem_repository=ordem_repo,
        user_repository=user_repo,
        servico_repository=None,  # Será implementado
        estoque_repository=None,  # Será implementado
        ordem_service=ordem_service
    )


def get_listar_ordens_use_case(
    ordem_repo=Depends(get_ordem_servico_repository)
) -> ListarOrdensServicoUseCase:
    return ListarOrdensServicoUseCase(ordem_repo)


def get_buscar_ordem_use_case(
    ordem_repo=Depends(get_ordem_servico_repository)
) -> BuscarOrdemServicoUseCase:
    return BuscarOrdemServicoUseCase(ordem_repo)


def get_atualizar_ordem_use_case(
    ordem_repo=Depends(get_ordem_servico_repository)
) -> AtualizarOrdemServicoUseCase:
    return AtualizarOrdemServicoUseCase(ordem_repo)