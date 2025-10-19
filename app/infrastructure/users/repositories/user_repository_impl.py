from sqlalchemy.orm import Session

from app.domain.users.entities.user_entities import UserEntity
from app.domain.users.repositories.user_repository import UserRepository


class SqlAlchemyUserRepository(UserRepository):
    def __init__(self, session: Session):
        self.session: Session = session

    def create(self, user: UserEntity) -> None:
        raise NotImplementedError

    def read_all(self) -> list[UserEntity]:
        raise NotImplementedError

    def read_by_id(self, user_id: str) -> UserEntity | None:
        raise NotImplementedError

    def read_by_email(self, email: str) -> UserEntity | None:
        raise NotImplementedError

    def update(self, user: UserEntity) -> None:
        raise NotImplementedError

    def delete(self, user_id: str) -> None:
        raise NotImplementedError
