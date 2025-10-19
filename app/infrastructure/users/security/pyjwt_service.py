from app.domain.users.services.jwt_service import JWTService


class PyJWTService(JWTService):
    def encode(self, payload: dict, expiration: int) -> str:
        raise NotImplementedError

    def decode(self, token: str) -> dict:
        raise NotImplementedError
