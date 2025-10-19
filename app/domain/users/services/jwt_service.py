from typing import Protocol


class JWTService(Protocol):
    """Porta para serviço de JWT."""

    def encode(self, payload: dict, expiration: int) -> str: ...
    def decode(self, token: str) -> dict: ...
