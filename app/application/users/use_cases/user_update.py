from datetime import datetime

from app.application.users.dto import UserOutput, UserUpdateInput
from app.domain.users.repositories.user_repository import UserRepository
from app.domain.users.services.password_hasher_service import PasswordHasher
from app.domain.users.value_objects.password import Password


class UserUpdateUseCase:
    def __init__(self, user_repository: UserRepository, hasher: PasswordHasher):
        self.user_repository = user_repository
        self.hasher: PasswordHasher = hasher

    def execute(self, user_id: str, user_data: UserUpdateInput) -> UserOutput:
        user = self.user_repository.read_by_id(user_id)

        if not user:
            raise ValueError("User not found")

        user.name = user_data.name
        user.phone = user_data.phone
        user.password = Password.from_plain(plain_password=user_data.password, hasher=self.hasher)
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
