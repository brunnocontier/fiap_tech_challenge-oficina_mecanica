from typing import Protocol

from app.domain.users.entities.user_entities import UserEntity


class JWTService(Protocol):
    """Porta para serviço de JWT."""

    def encode(self, payload: UserEntity, expiration: int) -> str: ...

    def decode(self, token: str) -> UserEntity: ...
