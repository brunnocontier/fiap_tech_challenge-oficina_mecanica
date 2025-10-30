from fastapi import APIRouter, Depends, HTTPException, status

from app.application.servicos.dtos import ServicoCreateInput, ServicoOutput
from app.application.servicos.use_cases import (
	ServicoCreateUseCase,
	ServicoDeleteUseCase,
	ServicoReadAllUseCase,
	ServicoReadByIdUseCase,
	ServicoUpdateUseCase,
)
from app.domain.servicos.exceptions.exceptions import (
	ServicoAlreadyExistsError,
	ServicoNotFoundError,
)
from app.presentation.users.api.dependencies.dependencies import get_current_user
from app.presentation.servicos.api.dependencies.dependencies import (
	get_create_servico_uc,
	get_delete_servico_uc,
	get_read_all_servico_uc,
	get_read_by_id_servico_uc,
	get_update_servico_uc,
)
from app.presentation.servicos.api.schemas.servico_request import ServicoCreateSchema, ServicoUpdateSchema
from app.presentation.servicos.api.schemas.servico_reponse import ServicoSchema

router = APIRouter()

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_servico(
	payload: ServicoCreateSchema,
	use_case: ServicoCreateUseCase = Depends(get_create_servico_uc),
	token: str = Depends(get_current_user),
) -> ServicoSchema:
	try:
		dto = ServicoCreateInput(
            nome_servico=payload.nome_servico,
			descricao_servico=payload.descricao_servico,
            preco_servico=payload.preco_servico,
            prazo_servico=payload.prazo_servico,
			is_active=payload.is_active,
            user_id=None,
			)
		result: ServicoOutput = use_case.execute(
			data=dto,
			cpf_cnpj_cliente=payload.cpf_cnpj_cliente
		)
		return ServicoSchema.from_dto(result)
	except ServicoAlreadyExistsError as e:
		raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
	except ServicoNotFoundError as e:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
	except Exception as e:
		raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/")
async def read_all_servicos(
	use_case: ServicoReadAllUseCase = Depends(get_read_all_servico_uc),
	token: str = Depends(get_current_user),
) -> list[ServicoSchema]:
	results = use_case.execute()
	return [ServicoSchema.from_dto(r) for r in results]


@router.get("/{servico_id}")
async def read_servico_by_id(
	servico_id: str,
	use_case: ServicoReadByIdUseCase = Depends(get_read_by_id_servico_uc),
	token: str = Depends(get_current_user),
) -> ServicoSchema:
	try:
		result: ServicoOutput = use_case.execute(servico_id=servico_id)
		return ServicoSchema.from_dto(result)
	except ServicoNotFoundError as e:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{servico_id}")
async def update_servico(
	servico_id: str,
	payload: ServicoUpdateSchema,
	use_case: ServicoUpdateUseCase = Depends(get_update_servico_uc),
	token: str = Depends(get_current_user),
) -> ServicoSchema:
	try:
		result: ServicoOutput = use_case.execute(servico_id=servico_id, data=payload.to_dto())
		return ServicoSchema.from_dto(result)
	except ServicoNotFoundError as e:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.delete("/{servico_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_servico(
	servico_id: str,
	use_case: ServicoDeleteUseCase = Depends(get_delete_servico_uc),
	token: str = Depends(get_current_user),
) -> None:
	try:
		use_case.execute(servico_id=servico_id)
	except ServicoNotFoundError as e:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
