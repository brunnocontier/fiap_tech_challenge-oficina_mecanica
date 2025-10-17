from datetime import datetime

from app.users.application.dto.user_input import UserUpdateInput
from app.users.application.dto.user_output import UserOutput
from app.users.domain.repositories.user_repository import UserRepository


class UserUpdateUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, user_id: str, user_data: UserUpdateInput) -> UserOutput:
        user = self.user_repository.read_by_id(user_id)

        if not user:
            raise ValueError("User not found")

        user.name = user_data.name
        user.phone = user_data.phone
        user.updated_at = datetime.now()

        self.user_repository.update(user)

        return UserOutput(
            id=user.id,
            email=user.email,
            name=user.name,
            cpf_cnpj=user.cpf_cnpj.value,
            phone=user.phone,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )
