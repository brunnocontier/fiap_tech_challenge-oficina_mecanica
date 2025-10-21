from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.application.users.use_cases import UserCreateUseCase, UserDeleteUseCase, UserReadAllUseCase, UserReadUseCase, UserUpdateUseCase
from app.application.users.use_cases.user_auth import UserAuthUseCase
from app.core.db import string_connection
from app.domain.users.exceptions.exceptions import UserNotFoundError
from app.infrastructure.database.connection import ConnectionSqlAlchemy
from app.infrastructure.users.repositories.user_repository_impl import SqlAlchemyUserRepository
from app.infrastructure.users.security.bcrypt_hasher import BcryptPasswordHasher
from app.infrastructure.users.security.pyjwt_service import PyJWTService

db_connection = ConnectionSqlAlchemy(string_connection=string_connection)
security = HTTPBearer()


def get_db_connection() -> Session:
    with db_connection.get_session() as session:
        return session


def get_user_repository(session=Depends(get_db_connection)):
    return SqlAlchemyUserRepository(
        session=session,
    )


def get_hasher():
    return BcryptPasswordHasher()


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
        )


def get_create_uc(repository=Depends(get_user_repository), hasher=Depends(get_hasher)) -> UserCreateUseCase:
    return UserCreateUseCase(repo=repository, hasher=hasher)


def get_auth_uc(repository=Depends(get_user_repository), hasher=Depends(get_hasher), jwt_service=Depends(get_jwt_service)) -> UserAuthUseCase:
    return UserAuthUseCase(
        repo=repository,
        hasher=hasher,
        jwt_service=jwt_service,
    )


def get_read_uc(repository=Depends(get_user_repository)) -> UserReadUseCase:
    return UserReadUseCase(repo=repository)


def get_read_all_uc(repository=Depends(get_user_repository)) -> UserReadAllUseCase:
    return UserReadAllUseCase(repo=repository)


def get_update_uc(repository=Depends(get_user_repository), hasher=Depends(get_hasher)) -> UserUpdateUseCase:
    return UserUpdateUseCase(repo=repository, hasher=hasher)


def get_delete_uc(repository=Depends(get_user_repository)) -> UserDeleteUseCase:
    return UserDeleteUseCase(repo=repository)
