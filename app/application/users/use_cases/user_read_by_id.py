from app.application.users.dto import UserOutput
from app.domain.users.exceptions.exceptions import UserNotFoundError
from app.domain.users.repositories.user_repository import UserRepository


class UserReadUseCase:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def execute(self, user_id: str) -> UserOutput:
        user = self.repo.read_by_id(user_id)

        if not user:
            raise UserNotFoundError("User not found")

        return UserOutput(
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
