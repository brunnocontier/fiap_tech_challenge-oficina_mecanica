from fastapi import APIRouter, Depends, HTTPException, status

from app.application.veiculos.dtos import VeiculoCreateInput, VeiculoOutput 
from app.application.veiculos.use_cases import (
    VeiculoCreateUseCase,
    VeiculoDeleteUseCase,
    VeiculoReadAllUseCase,
    VeiculoReadByIdUseCase,
    VeiculoReadByPlacaUseCase,
    VeiculoReadByProprietarioUseCase,
    VeiculoUpdateUseCase,
)
from app.domain.users.exceptions.exceptions import UserNotFoundError
from app.domain.veiculos.exceptions.exceptions import (
    InvalidPlacaError,
    VeiculoAlreadyExistsError,
    VeiculoNotFoundError,
)
from app.presentation.users.api.dependencies.dependencies import get_current_user
from app.presentation.veiculos.api.dependencies.dependencies import (
    get_create_veiculo_uc,
    get_delete_veiculo_uc,
    get_read_all_veiculo_uc,
    get_read_by_id_veiculo_uc,
    get_read_by_placa_veiculo_uc,
    get_read_by_proprietario_uc,
    get_update_veiculo_uc,
)
from app.presentation.veiculos.api.schemas.veiculo_request import VeiculoCreateSchema, VeiculoUpdateSchema
from app.presentation.veiculos.api.schemas.veiculo_response import VeiculoSchema

router = APIRouter()

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_veiculo(
    payload: VeiculoCreateSchema,
    use_case: VeiculoCreateUseCase = Depends(get_create_veiculo_uc),
    token: str = Depends(get_current_user),
) -> VeiculoSchema:
    try:
        dto = VeiculoCreateInput(
            placa=payload.placa,
            marca=payload.marca,
            modelo=payload.modelo,
            ano=payload.ano,
            cor=payload.cor,
            user_id=None,
        )

        result: VeiculoOutput = use_case.execute(
            data=dto,
            cpf_cnpj_cliente=payload.cpf_cnpj_cliente
        )
        
        return VeiculoSchema.from_dto(result)
    except VeiculoAlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except UserNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidPlacaError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/")
async def read_all_veiculos(
    use_case: VeiculoReadAllUseCase = Depends(get_read_all_veiculo_uc),
    token: str = Depends(get_current_user),
) -> list[VeiculoSchema]:
    results = use_case.execute()
    return [VeiculoSchema.from_dto(r) for r in results]


@router.get("/placa/{placa}")
async def read_veiculo_by_placa(
    placa: str,
    use_case: VeiculoReadByPlacaUseCase = Depends(get_read_by_placa_veiculo_uc),
    token: str = Depends(get_current_user),
) -> VeiculoSchema:
    try:
        result: VeiculoOutput = use_case.execute(placa=placa)
        return VeiculoSchema.from_dto(result)
    except VeiculoNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidPlacaError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/{veiculo_id}")
async def read_veiculo_by_id(
    veiculo_id: str,
    use_case: VeiculoReadByIdUseCase = Depends(get_read_by_id_veiculo_uc),
    token: str = Depends(get_current_user),
) -> VeiculoSchema:
    try:
        result: VeiculoOutput = use_case.execute(veiculo_id=veiculo_id)
        return VeiculoSchema.from_dto(result)
    except VeiculoNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.get("/proprietario/{cpf_cnpj}", response_model=list[VeiculoSchema])
async def read_veiculos_by_proprietario(
    cpf_cnpj: str,
    use_case: VeiculoReadByProprietarioUseCase = Depends(get_read_by_proprietario_uc),
    current_user: str = Depends(get_current_user)
) -> list[VeiculoSchema]:
    try:
        veiculos = use_case.execute(cpf_cnpj=cpf_cnpj)
        return [VeiculoSchema.from_dto(v) for v in veiculos]
        
    except UserNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.put("/{placa}")
async def update_veiculo(
    placa: str,
    payload: VeiculoUpdateSchema,
    use_case: VeiculoUpdateUseCase = Depends(get_update_veiculo_uc),
    token: str = Depends(get_current_user),
) -> VeiculoSchema:
    try:
        result: VeiculoOutput = use_case.execute(placa=placa, data=payload.to_dto())
        return VeiculoSchema.from_dto(result)
    except VeiculoNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidPlacaError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{placa}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_veiculo(
    placa: str,
    use_case: VeiculoDeleteUseCase = Depends(get_delete_veiculo_uc),
    token: str = Depends(get_current_user),
) -> None:
    try:
        use_case.execute(placa=placa)
    except VeiculoNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidPlacaError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))