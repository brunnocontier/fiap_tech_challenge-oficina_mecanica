from bcrypt import checkpw, gensalt, hashpw

from app.domain.users.services.password_hasher_service import PasswordHasher


class BcryptPasswordHasher(PasswordHasher):
    def hash(self, password: str) -> str:
        hashed = hashpw(password.encode("utf-8"), gensalt())

        return hashed.decode("utf-8")

    def verify(self, plain_password: str, hashed_password: str) -> bool:
        return checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))
