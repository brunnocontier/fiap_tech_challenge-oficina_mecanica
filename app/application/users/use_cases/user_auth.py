# Arquivo user_auth gerado automaticamente.


from app.application.users.dto import UserAuthenticateOutput, UserOutput, UserTokenOutput
from app.domain.users.exceptions.exceptions import InvalidCredentialsError, UnauthorizedError
from app.domain.users.repositories.user_repository import UserRepository
from app.domain.users.services.jwt_service import JWTService
from app.domain.users.services.password_hasher_service import PasswordHasher


class UserAuthUseCase:
    def __init__(self, repo: UserRepository, jwt_service: JWTService, hasher: PasswordHasher) -> None:
        self.repo = repo
        self.jwt_service = jwt_service
        self.hasher = hasher

    def execute(self, email: str, password: str) -> UserAuthenticateOutput:
        user = self.repo.read_by_email(email)

        if not user or not user.is_active or not user.password:
            raise UnauthorizedError("Invalid email or password")

        if not user or not self.hasher.verify(password, user.password.hashed_value):
            raise InvalidCredentialsError("Invalid email or password")

        token = self.jwt_service.encode(
            payload=user,
            expiration=3600,
        )

        return UserAuthenticateOutput(
            user=UserOutput(
                id=user.id,
                email=user.email,
                name=user.name,
                cpf_cnpj=user.cpf_cnpj.value if user.cpf_cnpj else None,
                phone=user.phone,
                is_active=user.is_active,
                role=user.role,
                created_at=user.created_at,
                updated_at=user.updated_at,
            ),
            token=UserTokenOutput(
                access_token=token,
            ),
        )
