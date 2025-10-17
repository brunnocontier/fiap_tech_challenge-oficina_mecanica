from typing import Protocol


class JWTService(Protocol):
    """Porta para serviço de JWT."""

    def encode(self, payload: dict) -> str: ...
    def decode(self, token: str) -> dict: ...
