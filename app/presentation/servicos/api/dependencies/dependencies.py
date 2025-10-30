from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.servicos.use_cases import (
	ServicoCreateUseCase,
    ServicoDeleteUseCase,
	ServicoReadAllUseCase,
    ServicoReadByIdUseCase,
	ServicoUpdateUseCase
)
from app.core.db import string_connection
from app.infrastructure.database.connection import ConnectionSqlAlchemy
from app.infrastructure.servicos.repositories.servicos_repository import SqlAlchemyServicoRepository
from app.presentation.users.api.dependencies.dependencies import get_user_repository

db_connection = ConnectionSqlAlchemy(string_connection=string_connection)

def get_db_connection() -> Session:
	with db_connection.get_session() as session:
		yield session

def get_servico_repository(session: Session = Depends(get_db_connection)):
	return SqlAlchemyServicoRepository(session=session)

def get_create_servico_uc(repository=Depends(get_servico_repository), user_repo=Depends(get_user_repository)) -> ServicoCreateUseCase:
	return ServicoCreateUseCase(repo=repository, user_repo=user_repo)

def get_read_all_servico_uc(repository=Depends(get_servico_repository)) -> ServicoReadAllUseCase:
	return ServicoReadAllUseCase(repo=repository)

def get_read_by_id_servico_uc(repository=Depends(get_servico_repository)) -> ServicoReadByIdUseCase:
	return ServicoReadByIdUseCase(repo=repository)

def get_update_servico_uc(repository=Depends(get_servico_repository)) -> ServicoUpdateUseCase:
	return ServicoUpdateUseCase(repo=repository)

def get_delete_servico_uc(repository=Depends(get_servico_repository)) -> ServicoDeleteUseCase:
	return ServicoDeleteUseCase(repo=repository)
