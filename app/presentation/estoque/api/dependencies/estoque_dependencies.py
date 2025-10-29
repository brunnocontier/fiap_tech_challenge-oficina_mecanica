from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.application.estoque.use_cases.estoque_use_case import EstoqueUseCase
from app.core.db import string_connection
from app.domain.users.exceptions.exceptions import UserNotFoundError
from app.infrastructure.database.connection import ConnectionSqlAlchemy
from app.infrastructure.estoque.repositories.estoque_repository import EstoqueRepositoryImpl
from app.infrastructure.users.security.pyjwt_service import PyJWTService

db_connection = ConnectionSqlAlchemy(string_connection=string_connection)
security = HTTPBearer()


def get_db_connection() -> Session:
    with db_connection.get_session() as session:
        return session


def get_estoque_repository(session=Depends(get_db_connection)):
    return EstoqueRepositoryImpl(session=session)


def get_estoque_use_case(estoque_repository=Depends(get_estoque_repository)):
    return EstoqueUseCase(estoque_repository=estoque_repository)


def get_jwt_service():
    return PyJWTService()


def get_current_user(
    token: HTTPAuthorizationCredentials = Depends(security),
    jwt_service: PyJWTService = Depends(get_jwt_service),
):
    try:
        user = jwt_service.decode(token.credentials)

        if user is None:
            raise UserNotFoundError
        return user
    except UserNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credentials are invalid",
            headers={"WWW-Authenticate": "Bearer"},
        )
