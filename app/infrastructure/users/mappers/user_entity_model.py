from typing import Optional

from app.domain.users.entities.user_entities import UserEntity
from app.domain.users.value_objects.cpf_cnpj import CpfCnpj
from app.domain.users.value_objects.password import Password
from app.infrastructure.users.db.models.user_model import UserModel


def to_entity(model: Optional[UserModel]) -> Optional[UserEntity]:
    """Converte ORM Model para Entity de domínio."""
    if not model:
        return None

    return UserEntity(
        id=model.id,
        email=model.email,
        password=Password(hashed_value=model.password),
        name=model.name,
        cpf_cnpj=CpfCnpj(model.cpf_cnpj),
        phone=model.phone,
        is_active=model.is_active,
        role=model.role,
        created_at=model.created_at,
        updated_at=model.updated_at,
    )


def to_model(entity: UserEntity) -> UserModel:
    """Converte Entity de domínio para ORM Model."""
    return UserModel(
        id=entity.id,
        email=entity.email,
        password=entity.password.hashed_value if entity.password else "",
        name=entity.name,
        cpf_cnpj=entity.cpf_cnpj.value if entity.cpf_cnpj else "",
        phone=entity.phone,
        is_active=entity.is_active,
        role=entity.role,
        created_at=entity.created_at,
        updated_at=entity.updated_at,
    )
