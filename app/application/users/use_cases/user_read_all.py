from typing import List

from app.application.users.dto import UserOutput
from app.domain.users.repositories.user_repository import UserRepository


class UserReadAllUseCase:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def execute(self) -> List[UserOutput]:
        users = self.repo.read_all()

        if not users:
            return []

        return [
            UserOutput(
                id=user.id,
                email=user.email,
                name=user.name,
                cpf_cnpj=user.cpf_cnpj.value if user.cpf_cnpj else None,
                phone=user.phone,
                is_active=user.is_active,
                role=user.role,
                created_at=user.created_at,
                updated_at=user.updated_at,
            )
            for user in users
        ]
