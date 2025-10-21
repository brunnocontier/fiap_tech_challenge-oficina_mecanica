from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from app.application.users.dto.user_output import UserOutput
from app.application.users.use_cases import (
    UserAuthUseCase,
    UserCreateUseCase,
    UserDeleteUseCase,
    UserReadAllUseCase,
    UserReadUseCase,
    UserUpdateUseCase,
)
from app.domain.users.exceptions.exceptions import (
    InvalidCpfCnpjError,
    InvalidCredentialsError,
    UnauthorizedError,
    UserAlreadyExistsError,
    UserNotFoundError,
)
from app.presentation.users.api.dependencies.dependencies import (
    get_auth_uc,
    get_create_uc,
    get_current_user,
    get_delete_uc,
    get_read_all_uc,
    get_read_uc,
    get_update_uc,
)
from app.presentation.users.api.schemas.user_request import UserCreateSchema, UserLoginSchema, UserUpdateSchema
from app.presentation.users.api.schemas.user_response import UserAuthenticateSchema, UserSchema

router = APIRouter()


@router.post("/authenticate")
def authenticate(payload: UserLoginSchema, use_case: UserAuthUseCase = Depends(get_auth_uc)) -> UserAuthenticateSchema:
    try:
        result = use_case.execute(
            email=payload.email,
            password=payload.password,
        )
        return UserAuthenticateSchema.from_dto(result)
    except UnauthorizedError as ue:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(ue))
    except InvalidCredentialsError as ice:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(ice))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/")
async def read_users(use_case: UserReadAllUseCase = Depends(get_read_all_uc), token: str = Depends(get_current_user)) -> List[UserSchema]:
    result: List[UserOutput] = use_case.execute()
    return [UserSchema.from_dto(user) for user in result]


@router.get("/{user_id}")
async def read_user(user_id: str, use_case: UserReadUseCase = Depends(get_read_uc), token: str = Depends(get_current_user)) -> UserSchema:
    result: UserOutput = use_case.execute(user_id=user_id)
    return UserSchema.from_dto(result)


@router.post("/")
async def create_user(
    payload: UserCreateSchema, use_case: UserCreateUseCase = Depends(get_create_uc), token: str = Depends(get_current_user)
) -> UserSchema:
    try:
        result: UserOutput = use_case.execute(user_data=payload.to_dto())
        return UserSchema.from_dto(result)
    except UserAlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except InvalidCpfCnpjError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.put("/{user_id}")
async def update_user(
    user_id: str, payload: UserUpdateSchema, use_case: UserUpdateUseCase = Depends(get_update_uc), token: str = Depends(get_current_user)
) -> UserSchema:
    try:
        result: UserOutput = use_case.execute(user_id=user_id, user_data=payload.to_dto())

        return UserSchema.from_dto(result)
    except UserNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: str, use_case: UserDeleteUseCase = Depends(get_delete_uc), token: str = Depends(get_current_user)) -> None:
    try:
        use_case.execute(user_id=user_id)
    except UserNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
