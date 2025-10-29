from app.application.users.dto import UserOutput, UserUpdateInput
from app.domain.users.exceptions.exceptions import UserNotFoundError
from app.domain.users.repositories.user_repository import UserRepository
from app.domain.users.services.password_hasher_service import PasswordHasher
from app.domain.users.value_objects.password import Password


class UserUpdateUseCase:
    def __init__(self, repo: UserRepository, hasher: PasswordHasher):
        self.repo = repo
        self.hasher: PasswordHasher = hasher

    def execute(self, user_id: str, user_data: UserUpdateInput) -> UserOutput:
        user = self.repo.read_by_id(user_id)

        if not user:
            raise UserNotFoundError("User not found")

        if user_data.name:
            user.name = user_data.name
        if user_data.phone:
            user.phone = user_data.phone
        if user_data.password:
            user.password = Password.from_plain(plain_password=user_data.password, hasher=self.hasher)

        self.repo.update(user)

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
