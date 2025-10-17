from typing import List

from app.users.application.dto.user_output import UserOutput
from app.users.domain.repositories.user_repository import UserRepository


class UserReadAllUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self) -> List[UserOutput]:
        users = self.user_repository.read_all()

        if not users:
            return []

        return [
            UserOutput(
                id=user.id,
                email=user.email,
                name=user.name,
                cpf_cnpj=user.cpf_cnpj.value,
                phone=user.phone,
                is_active=user.is_active,
                created_at=user.created_at,
                updated_at=user.updated_at,
            )
            for user in users
        ]
