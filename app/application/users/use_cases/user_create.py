import uuid

from app.application.users.dto.user_input import UserCreateInput
from app.application.users.dto.user_output import UserOutput
from app.domain.users.entities.user_entities import UserEntity
from app.domain.users.exceptions.exceptions import UserAlreadyExistsError
from app.domain.users.repositories.user_repository import UserRepository
from app.domain.users.services.password_hasher_service import PasswordHasher
from app.domain.users.value_objects.cpf_cnpj import CpfCnpj
from app.domain.users.value_objects.password import Password


class UserCreateUseCase:
    def __init__(self, repo: UserRepository, hasher: PasswordHasher):
        self.repo = repo
        self.hasher = hasher

    def execute(self, user_data: UserCreateInput) -> UserOutput:
        user_exists = self.repo.read_by_email(user_data.email)

        if user_exists:
            raise UserAlreadyExistsError("User with this email already exists")

        user_entity = UserEntity(
            id=str(uuid.uuid4()),
            email=user_data.email,
            password=Password.from_plain(user_data.password, self.hasher),
            name=user_data.name,
            cpf_cnpj=CpfCnpj(value=user_data.cpf_cnpj) if user_data.cpf_cnpj else None,
            phone=user_data.phone if user_data.phone else None,
            is_active=True,
            role=user_data.role,
        )

        self.repo.create(user=user_entity)

        return UserOutput(
            id=user_entity.id,
            email=user_entity.email,
            name=user_entity.name,
            cpf_cnpj=user_entity.cpf_cnpj.value if user_entity.cpf_cnpj else None,
            phone=user_entity.phone,
            is_active=user_entity.is_active,
            role=user_entity.role,
            created_at=user_entity.created_at,
            updated_at=user_entity.updated_at,
        )
