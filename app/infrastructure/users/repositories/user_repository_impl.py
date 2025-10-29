from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.users.entities.user_entities import UserEntity
from app.domain.users.repositories.user_repository import UserRepository
from app.infrastructure.users.db.models.user_model import UserModel
from app.infrastructure.users.mappers.user_entity_model import to_entity, to_model


class SqlAlchemyUserRepository(UserRepository):
    def __init__(self, session: Session):
        self.session: Session = session

    def create(self, user: UserEntity) -> None:
        user_model = to_model(user)

        self.session.add(user_model)
        self.session.commit()

    def read_all(self) -> list[UserEntity]:
        stmt = select(UserModel)

        result = self.session.execute(stmt).scalars().all()

        return [to_entity(row) for row in result]

    def read_by_id(self, user_id: str) -> UserEntity | None:
        stmt = select(UserModel).where(UserModel.id == user_id)

        result = self.session.execute(stmt).scalar()

        return to_entity(result)

    def read_by_cpf_cnpj(self, cpf_cnpj: str) -> UserEntity | None:
        stmt = select(UserModel).where(UserModel.cpf_cnpj == cpf_cnpj)

        result = self.session.execute(stmt).scalar()

        return to_entity(result)

    def read_by_email(self, email: str) -> UserEntity | None:
        stmt = select(UserModel).where(UserModel.email == email)

        result = self.session.execute(stmt).scalar()

        return to_entity(result)

    def update(self, user: UserEntity) -> None:
        stmt = select(UserModel).where(UserModel.id == user.id)

        result = self.session.execute(stmt).scalar()

        if result:
            user_dict = user.to_dict()
            user_dict.pop("id", None)
            user_dict.pop("created_at", None)
            user_dict.pop("updated_at", None)

            for key, value in user_dict.items():
                setattr(result, key, value)

            if user.password:
                result.password = user.password.hashed_value

            self.session.commit()

    def delete(self, user_id: str) -> None:
        stmt = select(UserModel).where(UserModel.id == user_id)

        result = self.session.execute(stmt).scalar()

        if result:
            self.session.delete(result)
            self.session.commit()
