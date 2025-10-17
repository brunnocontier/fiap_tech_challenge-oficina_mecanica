# Arquivo user_auth gerado automaticamente.


from app.users.application.dto.user_output import UserAuthenticateOutput, UserOutput, UserTokenOutput
from app.users.domain.repositories.user_repository import UserRepository
from app.users.domain.services.jwt_service import JWTService
from app.users.domain.services.password_hasher_service import PasswordHasher


class UserAuthUseCase:
    def __init__(self, repo: UserRepository, jwt_service: JWTService, hasher: PasswordHasher) -> None:
        self.repo = repo
        self.jwt_service = jwt_service
        self.hasher = hasher

    def execute(self, email: str, password: str) -> UserAuthenticateOutput:
        user = self.repo.read_by_email(email)

        if not user or not self.hasher.verify(password, user.password.hashed_value):
            raise ValueError("Invalid email or password")

        token = self.jwt_service.encode(
            {
                "id": user.id,
                "email": user.email,
                "name": user.name,
                "cpf_cnpj": user.cpf_cnpj,
            },
            expiration=3600,
        )

        return UserAuthenticateOutput(
            user=UserOutput(
                id=user.id,
                email=user.email,
                name=user.name,
                cpf_cnpj=user.cpf_cnpj.value,
                phone=user.phone,
                is_active=user.is_active,
                created_at=user.created_at,
                updated_at=user.updated_at,
            ),
            token=UserTokenOutput(
                access_token=token,
            ),
        )
