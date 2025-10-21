from app.domain.users.exceptions.exceptions import UserNotFoundError
from app.domain.users.repositories.user_repository import UserRepository


class UserDeleteUseCase:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def execute(self, user_id: str) -> None:
        user = self.repo.read_by_id(user_id)

        if not user:
            raise UserNotFoundError("User not found")

        self.repo.delete(user_id)
