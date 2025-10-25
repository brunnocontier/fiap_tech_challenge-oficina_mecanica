from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.veiculos.use_cases import (
    VeiculoCreateUseCase,
    VeiculoDeleteUseCase,
    VeiculoReadAllUseCase,
    VeiculoReadByIdUseCase,
    VeiculoReadByPlacaUseCase,
    VeiculoUpdateUseCase,
)
from app.core.db import string_connection
from app.infrastructure.database.connection import ConnectionSqlAlchemy
from app.infrastructure.veiculos.repositories.veiculos_repository import SqlAlchemyVeiculoRepository

db_connection = ConnectionSqlAlchemy(string_connection=string_connection)

def get_db_connection() -> Session:
    with db_connection.get_session() as session:
        yield session

def get_veiculo_repository(session: Session = Depends(get_db_connection)):
    return SqlAlchemyVeiculoRepository(session=session)


def get_create_veiculo_uc(repository=Depends(get_veiculo_repository)) -> VeiculoCreateUseCase:
    return VeiculoCreateUseCase(repo=repository)


def get_read_all_veiculo_uc(repository=Depends(get_veiculo_repository)) -> VeiculoReadAllUseCase:
    return VeiculoReadAllUseCase(repo=repository)


def get_read_by_id_veiculo_uc(repository=Depends(get_veiculo_repository)) -> VeiculoReadByIdUseCase:
    return VeiculoReadByIdUseCase(repo=repository)


def get_read_by_placa_veiculo_uc(repository=Depends(get_veiculo_repository)) -> VeiculoReadByPlacaUseCase:
    return VeiculoReadByPlacaUseCase(repo=repository)


def get_update_veiculo_uc(repository=Depends(get_veiculo_repository)) -> VeiculoUpdateUseCase:
    return VeiculoUpdateUseCase(repo=repository)


def get_delete_veiculo_uc(repository=Depends(get_veiculo_repository)) -> VeiculoDeleteUseCase:
    return VeiculoDeleteUseCase(repo=repository)