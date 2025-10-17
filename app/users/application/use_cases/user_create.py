import uuid
from datetime import datetime, timezone

from app.users.application.dto.user_input import CreateUserInput
from app.users.application.dto.user_output import UserOutput
from app.users.domain.entities.user_entities import UserEntity
from app.users.domain.repositories.user_repository import UserRepository
from app.users.domain.services.password_hasher_service import PasswordHasher
from app.users.domain.value_objects.cpf_cnpj import CpfCnpj
from app.users.domain.value_objects.password import Password


class UserCreateUseCase:
    def __init__(self, repo: UserRepository, hasher: PasswordHasher):
        self.repo = repo
        self.hasher = hasher

    def execute(self, user_data: CreateUserInput) -> UserOutput:
        now = datetime.now(timezone.utc)

        user_entity = UserEntity(
            id=str(uuid.uuid4()),
            email=user_data.email,
            password=Password.from_plain(user_data.password, self.hasher),
            name=user_data.name,
            cpf_cnpj=CpfCnpj(value=user_data.cpf_cnpj),
            phone=user_data.phone,
            is_active=True,
            created_at=now,
            updated_at=now,
        )

        self.repo.create(user=user_entity)

        return UserOutput(
            id=user_entity.id,
            email=user_entity.email,
            name=user_entity.name,
            cpf_cnpj=user_entity.cpf_cnpj.value,
            phone=user_entity.phone,
            is_active=user_entity.is_active,
            created_at=user_entity.created_at,
            updated_at=user_entity.updated_at,
        )
