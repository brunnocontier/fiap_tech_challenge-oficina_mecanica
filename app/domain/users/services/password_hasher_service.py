from typing import Protocol


class PasswordHasher(Protocol):
    """Porta para serviço de hash de senha."""

    def hash(self, password: str) -> str: ...
    def verify(self, plain_password: str, hashed_password: str) -> bool: ...
